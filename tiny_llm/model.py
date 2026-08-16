"""A very small language model, written so you can read every step.

A large language model (LLM) is a next-token predictor:

    given some tokens so far, score every possible next token,
    then sample one and append it. Repeat.

GPT, Claude, and this toy model all do that loop. The differences are
scale (how many parameters), tokenizer (characters vs subwords), and
architecture (a lookup table vs a transformer).

This file has two models that share the same loop:

1. CountBigramLM  — count how often character B follows character A.
2. NeuralNgramLM  — a tiny neural net that looks at the last N characters.

No GPU, no PyTorch. The neural net is a few numpy matrices and SGD.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
DEFAULT_CORPUS = ROOT / "corpus.txt"


# ---------------------------------------------------------------------------
# Tokens
# ---------------------------------------------------------------------------
#
# Real LLMs split text into subword pieces ("ing", "tion", ...). The simplest
# tokenizer treats each character as a token. A small vocab makes the rest of
# the math easy to print and debug.


@dataclass
class CharTokenizer:
    """Map characters <-> integer ids. Unknown characters become ``?``."""

    stoi: dict[str, int]
    itos: dict[int, str]

    @classmethod
    def from_text(cls, text: str) -> CharTokenizer:
        chars = sorted(set(text) | {"?"})
        stoi = {ch: i for i, ch in enumerate(chars)}
        itos = {i: ch for ch, i in stoi.items()}
        return cls(stoi=stoi, itos=itos)

    @property
    def vocab_size(self) -> int:
        return len(self.stoi)

    def encode(self, text: str) -> list[int]:
        unk = self.stoi["?"]
        return [self.stoi.get(ch, unk) for ch in text]

    def decode(self, ids: list[int]) -> str:
        return "".join(self.itos[i] for i in ids)


def load_corpus(path: Path | None = None) -> str:
    return (path or DEFAULT_CORPUS).read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Sampling
# ---------------------------------------------------------------------------


def softmax(logits: np.ndarray, temperature: float = 1.0) -> np.ndarray:
    """Turn raw scores into a probability distribution that sums to 1.

    Temperature < 1 makes the model more confident (peakier).
    Temperature > 1 makes it more random (flatter).
    """
    scaled = logits / max(temperature, 1e-6)
    shifted = scaled - np.max(scaled, axis=-1, keepdims=True)
    exp = np.exp(shifted)
    return exp / np.sum(exp, axis=-1, keepdims=True)


def sample_from_probs(probs: np.ndarray, rng: np.random.Generator) -> int:
    return int(rng.choice(len(probs), p=probs))


# ---------------------------------------------------------------------------
# Model 1: count-based bigram
# ---------------------------------------------------------------------------
#
# A bigram model only looks at the previous character. Training is counting:
#
#     counts[prev][next] += 1
#
# Generation is sampling:
#
#     next ~ counts[prev] / sum(counts[prev])
#
# This is already a language model. It is just a very forgetful one.


class CountBigramLM:
    def __init__(self, vocab_size: int) -> None:
        # +1 on every cell is Laplace smoothing so unseen pairs are not
        # probability 0 (which would make log-loss infinite).
        self.counts = np.ones((vocab_size, vocab_size), dtype=np.float64)

    def train(self, ids: list[int]) -> None:
        for prev, nxt in zip(ids, ids[1:]):
            self.counts[prev, nxt] += 1

    def probs(self, prev_id: int) -> np.ndarray:
        row = self.counts[prev_id]
        return row / row.sum()

    def generate(
        self,
        tokenizer: CharTokenizer,
        prompt: str,
        n_tokens: int,
        temperature: float = 1.0,
        seed: int | None = None,
    ) -> str:
        rng = np.random.default_rng(seed)
        ids = tokenizer.encode(prompt) or [0]
        for _ in range(n_tokens):
            logits = np.log(self.probs(ids[-1]))
            nxt = sample_from_probs(softmax(logits, temperature), rng)
            ids.append(nxt)
        return tokenizer.decode(ids)


# ---------------------------------------------------------------------------
# Model 2: neural n-gram (Bengio-style MLP)
# ---------------------------------------------------------------------------
#
# Same job as the bigram, but:
#   - look at the last `context` characters, not just one
#   - store knowledge in matrices instead of a count table
#   - learn those matrices by gradient descent
#
# Forward pass for one next-character prediction:
#
#   ids      -> embed lookup          (context, d_embed)
#            -> flatten               (context * d_embed,)
#            -> Linear + tanh         (d_hidden,)
#            -> Linear                (vocab,) logits
#            -> softmax               probabilities
#
# Loss is cross-entropy: -log(probability of the true next character).
# That is the same training objective used by GPT-style LLMs.


class NeuralNgramLM:
    def __init__(
        self,
        vocab_size: int,
        context: int = 8,
        d_embed: int = 16,
        d_hidden: int = 64,
        seed: int = 0,
    ) -> None:
        self.vocab_size = vocab_size
        self.context = context
        rng = np.random.default_rng(seed)
        # Small random start; scale keeps tanh from saturating immediately.
        self.embed = rng.normal(0, 0.1, (vocab_size, d_embed))
        self.w1 = rng.normal(0, 0.1, (context * d_embed, d_hidden))
        self.b1 = np.zeros(d_hidden)
        self.w2 = rng.normal(0, 0.1, (d_hidden, vocab_size))
        self.b2 = np.zeros(vocab_size)

    def _forward(self, batch_ids: np.ndarray) -> tuple[np.ndarray, dict]:
        """batch_ids: (batch, context) integer ids -> logits (batch, vocab)."""
        x = self.embed[batch_ids]  # (B, T, D)
        x_flat = x.reshape(len(batch_ids), -1)
        h_pre = x_flat @ self.w1 + self.b1
        h = np.tanh(h_pre)
        logits = h @ self.w2 + self.b2
        cache = {"ids": batch_ids, "x_flat": x_flat, "h": h}
        return logits, cache

    def _backward(self, cache: dict, d_logits: np.ndarray) -> None:
        """Write parameter gradients onto the tensors in ``cache['grads']``."""
        h = cache["h"]
        x_flat = cache["x_flat"]
        ids = cache["ids"]
        batch, context = ids.shape
        d_embed = self.embed.shape[1]

        d_w2 = h.T @ d_logits
        d_b2 = d_logits.sum(axis=0)
        d_h = d_logits @ self.w2.T
        d_h_pre = d_h * (1.0 - h**2)  # d(tanh)/dx = 1 - tanh(x)^2
        d_w1 = x_flat.T @ d_h_pre
        d_b1 = d_h_pre.sum(axis=0)
        d_x_flat = d_h_pre @ self.w1.T
        d_x = d_x_flat.reshape(batch, context, d_embed)

        d_embed_tbl = np.zeros_like(self.embed)
        np.add.at(d_embed_tbl, ids, d_x)

        cache["grads"] = {
            "embed": d_embed_tbl,
            "w1": d_w1,
            "b1": d_b1,
            "w2": d_w2,
            "b2": d_b2,
        }

    def loss_and_grad(self, batch_ids: np.ndarray, targets: np.ndarray) -> float:
        logits, cache = self._forward(batch_ids)
        probs = softmax(logits)
        batch = len(targets)
        # Average negative log-likelihood of the true next character.
        loss = float(-np.log(probs[np.arange(batch), targets] + 1e-12).mean())
        d_logits = probs
        d_logits[np.arange(batch), targets] -= 1.0
        d_logits /= batch
        self._backward(cache, d_logits)
        self._grads = cache["grads"]
        return loss

    def train(
        self,
        ids: list[int],
        steps: int = 400,
        batch_size: int = 32,
        lr: float = 0.3,
        seed: int = 0,
        log_every: int = 50,
        verbose: bool = True,
    ) -> list[float]:
        """SGD on random windows of ``context`` characters.

        Returns the loss after each logged step so you can see it fall.
        """
        rng = np.random.default_rng(seed)
        data = np.array(ids, dtype=np.int64)
        max_start = len(data) - self.context - 1
        if max_start <= 0:
            raise ValueError("corpus is shorter than context+1")

        history: list[float] = []
        for step in range(1, steps + 1):
            starts = rng.integers(0, max_start + 1, size=batch_size)
            batch = np.stack([data[s : s + self.context] for s in starts])
            targets = np.array([data[s + self.context] for s in starts])
            loss = self.loss_and_grad(batch, targets)
            self.embed -= lr * self._grads["embed"]
            self.w1 -= lr * self._grads["w1"]
            self.b1 -= lr * self._grads["b1"]
            self.w2 -= lr * self._grads["w2"]
            self.b2 -= lr * self._grads["b2"]
            if step == 1 or step % log_every == 0 or step == steps:
                history.append(loss)
                if verbose:
                    print(f"  step {step:4d}/{steps}  loss={loss:.3f}")
        return history

    def generate(
        self,
        tokenizer: CharTokenizer,
        prompt: str,
        n_tokens: int,
        temperature: float = 0.8,
        seed: int | None = None,
    ) -> str:
        rng = np.random.default_rng(seed)
        ids = tokenizer.encode(prompt)
        pad = tokenizer.encode(" ")[0]
        while len(ids) < self.context:
            ids.insert(0, pad)
        for _ in range(n_tokens):
            window = np.array([ids[-self.context :]], dtype=np.int64)
            logits, _ = self._forward(window)
            nxt = sample_from_probs(softmax(logits[0], temperature), rng)
            ids.append(nxt)
        # Drop the padding we prepended, keep the original prompt + new chars.
        extra_pad = max(0, self.context - len(tokenizer.encode(prompt)))
        return tokenizer.decode(ids[extra_pad:])
