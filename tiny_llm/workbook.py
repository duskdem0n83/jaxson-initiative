"""YOUR code: a tiny character-level language model.

Edit this file. After each exercise:

    python3 -m unittest tiny_llm.test_workbook.Exercise1 -v
    python3 -m unittest tiny_llm.test_workbook -v

Then:

    python3 -m tiny_llm

Do not open solution.py until you have tried the exercise. The comments
tell you *what* to implement, not the finished lines.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
DEFAULT_CORPUS = ROOT / "corpus.txt"


def load_corpus(path: Path | None = None) -> str:
    return (path or DEFAULT_CORPUS).read_text(encoding="utf-8")


def sample_from_probs(probs: np.ndarray, rng: np.random.Generator) -> int:
    """Pick one index using the probability row ``probs`` (must sum to 1)."""
    return int(rng.choice(len(probs), p=probs))


# ---------------------------------------------------------------------------
# Exercise 1 — tokenizer
# ---------------------------------------------------------------------------
#
# Neural nets want integers, not letters. The simplest tokenizer treats each
# character as a token.
#
#   "cat" -> [id("c"), id("a"), id("t")]
#
# Build two maps:
#   stoi: character -> id
#   itos: id -> character
#
# Always include "?" so unknown characters have somewhere to go.


@dataclass
class CharTokenizer:
    stoi: dict[str, int]
    itos: dict[int, str]

    @classmethod
    def from_text(cls, text: str) -> CharTokenizer:
        """Return a tokenizer whose vocab is sorted(set(text) | {"?"})."""
        raise NotImplementedError("Exercise 1a: CharTokenizer.from_text")

    @property
    def vocab_size(self) -> int:
        return len(self.stoi)

    def encode(self, text: str) -> list[int]:
        """List of ids. Characters missing from stoi must become the "?" id."""
        raise NotImplementedError("Exercise 1b: encode")

    def decode(self, ids: list[int]) -> str:
        """Join the characters for these ids back into a string."""
        raise NotImplementedError("Exercise 1c: decode")


# ---------------------------------------------------------------------------
# Exercise 2 — softmax
# ---------------------------------------------------------------------------
#
# Logits are raw scores. Softmax turns them into probabilities:
#
#   p_i = exp(z_i / T) / sum_j exp(z_j / T)
#
# Subtract the max of z before exp so large numbers do not overflow.
# ``temperature`` T: smaller T = peakier (more confident), larger T = flatter.


def softmax(logits: np.ndarray, temperature: float = 1.0) -> np.ndarray:
    """Return probabilities that sum to 1 along the last axis."""
    raise NotImplementedError("Exercise 2: softmax")


# ---------------------------------------------------------------------------
# Exercise 3 — count-based bigram
# ---------------------------------------------------------------------------
#
# A bigram model only looks at the previous character.
#
#   counts[prev_id, next_id] += 1
#
# Then:
#
#   P(next | prev) = counts[prev] / sum(counts[prev])
#
# self.counts starts as ones (Laplace smoothing) so no pair has probability 0.


class CountBigramLM:
    def __init__(self, vocab_size: int) -> None:
        self.counts = np.ones((vocab_size, vocab_size), dtype=np.float64)

    def train(self, ids: list[int]) -> None:
        """Add 1 to counts[prev, next] for every neighboring pair in ids."""
        raise NotImplementedError("Exercise 3a: CountBigramLM.train")

    def probs(self, prev_id: int) -> np.ndarray:
        """Return a 1-D array of P(next | prev_id). Must sum to 1."""
        raise NotImplementedError("Exercise 3b: CountBigramLM.probs")

    def generate(
        self,
        tokenizer: CharTokenizer,
        prompt: str,
        n_tokens: int,
        temperature: float = 1.0,
        seed: int | None = None,
    ) -> str:
        """Exercise 4 — generation loop (same loop a real LLM uses).

        1. Encode the prompt to ids (if empty, start from [0]).
        2. Repeat n_tokens times:
             - take probabilities for ids[-1]
             - convert to logits with np.log, then softmax(..., temperature)
             - sample_from_probs(...)
             - append the new id
        3. Decode and return the full string (prompt + new characters).
        """
        raise NotImplementedError("Exercise 4: CountBigramLM.generate")


# ---------------------------------------------------------------------------
# Exercises 5–7 — neural n-gram
# ---------------------------------------------------------------------------
#
# Same job as the bigram, but look at the last ``context`` characters and
# store the pattern in matrices.
#
# Forward:
#
#   ids (B, T)  -> embed lookup (B, T, D)
#               -> flatten      (B, T*D)
#               -> x @ W1 + b1  -> tanh -> h     (B, H)
#               -> h @ W2 + b2  -> logits        (B, V)
#
# Loss: average -log(p_true). That is what GPT trains too.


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
        self.embed = rng.normal(0, 0.1, (vocab_size, d_embed))
        self.w1 = rng.normal(0, 0.1, (context * d_embed, d_hidden))
        self.b1 = np.zeros(d_hidden)
        self.w2 = rng.normal(0, 0.1, (d_hidden, vocab_size))
        self.b2 = np.zeros(vocab_size)

    def _forward(self, batch_ids: np.ndarray) -> tuple[np.ndarray, dict]:
        """Exercise 5.

        batch_ids shape: (batch, context) integer ids.
        Return (logits, cache) where logits is (batch, vocab_size).

        cache must include whatever _backward needs. A working set is:
            ids, x_flat, h
        """
        raise NotImplementedError("Exercise 5: NeuralNgramLM._forward")

    def _backward(self, cache: dict, d_logits: np.ndarray) -> None:
        """Exercise 6 — backprop (optional if you want to derive it).

        You are given dL/dlogits. Store param gradients in cache["grads"]:
            embed, w1, b1, w2, b2

        Recipe (matrix multiply Y = X @ W + b, dL/dY = G):
            dW = X.T @ G
            db = G.sum(axis=0)
            dX = G @ W.T

        tanh'(z) = 1 - tanh(z)^2 = 1 - h^2

        Embedding gradients: zeros_like(self.embed), then
            np.add.at(d_embed, ids, d_x)
        because the same character can appear more than once in a batch.
        """
        raise NotImplementedError("Exercise 6: NeuralNgramLM._backward")

    def loss_and_grad(self, batch_ids: np.ndarray, targets: np.ndarray) -> float:
        """Exercise 7.

        1. logits, cache = self._forward(batch_ids)
        2. probs = softmax(logits)
        3. loss = mean of -log(probs[row, targets[row]] + 1e-12)
        4. d_logits starts as a copy of probs
           d_logits[row, targets[row]] -= 1
           d_logits /= batch_size
           (this is the softmax + cross-entropy gradient)
        5. self._backward(cache, d_logits)
        6. self._grads = cache["grads"]
        7. return the loss as a Python float
        """
        raise NotImplementedError("Exercise 7: NeuralNgramLM.loss_and_grad")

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
        """SGD. Batch windows are built for you; implement ``_sgd_step``."""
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
            self._sgd_step(lr)

            if step == 1 or step % log_every == 0 or step == steps:
                history.append(loss)
                if verbose:
                    print(f"  step {step:4d}/{steps}  loss={loss:.3f}")
        return history

    def _sgd_step(self, lr: float) -> None:
        """Exercise 7b: ``param -= lr * self._grads[name]`` for embed, w1, b1, w2, b2."""
        raise NotImplementedError("Exercise 7b: SGD parameter update")

    def generate(
        self,
        tokenizer: CharTokenizer,
        prompt: str,
        n_tokens: int,
        temperature: float = 0.8,
        seed: int | None = None,
    ) -> str:
        """Exercise 8.

        1. Encode prompt. Pad on the LEFT with space-ids until length >= context.
        2. n_tokens times:
             window = last ``context`` ids, shape (1, context)
             logits, _ = self._forward(window)
             sample from softmax(logits[0], temperature)
             append
        3. Decode. Drop any left-padding you added so the string starts
           with the original prompt.
        """
        raise NotImplementedError("Exercise 8: NeuralNgramLM.generate")
