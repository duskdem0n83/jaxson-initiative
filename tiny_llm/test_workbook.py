"""Tests against YOUR code in workbook.py.

Unfinished exercises skip (NotImplementedError). They turn into pass/fail
once you fill them in:

    python3 -m unittest tiny_llm.test_workbook.Exercise1 -v
    python3 -m unittest tiny_llm.test_workbook -v
"""

from __future__ import annotations

import unittest
from collections.abc import Callable
from typing import TypeVar

import numpy as np

from tiny_llm.workbook import (
    CharTokenizer,
    CountBigramLM,
    NeuralNgramLM,
    load_corpus,
    softmax,
)

T = TypeVar("T")


def skip_unfinished(fn: Callable[..., T], *args, **kwargs) -> T:
    try:
        return fn(*args, **kwargs)
    except NotImplementedError as exc:
        raise unittest.SkipTest(str(exc) or "not implemented yet") from exc


class Exercise1Tokenizer(unittest.TestCase):
    def test_roundtrip(self) -> None:
        tok = skip_unfinished(CharTokenizer.from_text, "ab")
        encoded = skip_unfinished(tok.encode, "ba")
        self.assertEqual(skip_unfinished(tok.decode, encoded), "ba")

    def test_unknown_becomes_question_mark(self) -> None:
        tok = skip_unfinished(CharTokenizer.from_text, "a")
        encoded = skip_unfinished(tok.encode, "z")
        self.assertEqual(skip_unfinished(tok.decode, encoded), "?")


class Exercise2Softmax(unittest.TestCase):
    def test_rows_sum_to_one(self) -> None:
        probs = skip_unfinished(softmax, np.array([[1.0, 2.0, 3.0], [0.0, 0.0, 0.0]]))
        np.testing.assert_allclose(probs.sum(axis=-1), [1.0, 1.0], atol=1e-6)

    def test_higher_logit_gets_higher_prob(self) -> None:
        probs = skip_unfinished(softmax, np.array([1.0, 3.0]))
        self.assertGreater(probs[1], probs[0])


class Exercise3CountBigram(unittest.TestCase):
    def test_learns_deterministic_pair(self) -> None:
        tok = skip_unfinished(CharTokenizer.from_text, "ab")
        model = CountBigramLM(tok.vocab_size)
        skip_unfinished(model.train, tok.encode("ab" * 40))
        probs = skip_unfinished(model.probs, tok.stoi["a"])
        self.assertGreater(probs[tok.stoi["b"]], 0.9)

    def test_probs_sum_to_one(self) -> None:
        tok = skip_unfinished(CharTokenizer.from_text, "ab")
        model = CountBigramLM(tok.vocab_size)
        skip_unfinished(model.train, tok.encode("ab"))
        probs = skip_unfinished(model.probs, tok.stoi["a"])
        self.assertAlmostEqual(float(probs.sum()), 1.0, places=6)


class Exercise4GenerateBigram(unittest.TestCase):
    def test_generate_length(self) -> None:
        text = load_corpus()
        tok = skip_unfinished(CharTokenizer.from_text, text)
        model = CountBigramLM(tok.vocab_size)
        skip_unfinished(model.train, tok.encode(text))
        out = skip_unfinished(model.generate, tok, "the ", 20, seed=1)
        self.assertEqual(len(out), len("the ") + 20)
        self.assertTrue(out.startswith("the "))


class Exercise5Forward(unittest.TestCase):
    def test_logits_shape(self) -> None:
        tok = skip_unfinished(CharTokenizer.from_text, "abc")
        model = NeuralNgramLM(tok.vocab_size, context=3, d_embed=4, d_hidden=8, seed=0)
        batch = np.array([tok.encode("abc"), tok.encode("bca")], dtype=np.int64)
        logits, cache = skip_unfinished(model._forward, batch)
        self.assertEqual(logits.shape, (2, tok.vocab_size))
        self.assertIsInstance(cache, dict)


class Exercise6and7Train(unittest.TestCase):
    def test_loss_falls_on_tiny_corpus(self) -> None:
        text = "the cat sat on the mat. " * 20
        tok = skip_unfinished(CharTokenizer.from_text, text)
        model = NeuralNgramLM(tok.vocab_size, context=4, d_embed=8, d_hidden=16, seed=0)
        history = skip_unfinished(
            model.train,
            tok.encode(text),
            steps=80,
            batch_size=16,
            lr=0.5,
            seed=0,
            log_every=80,
            verbose=False,
        )
        self.assertLess(history[-1], history[0])


class Exercise8GenerateNeural(unittest.TestCase):
    def test_generate_keeps_prompt(self) -> None:
        text = load_corpus()
        tok = skip_unfinished(CharTokenizer.from_text, text)
        model = NeuralNgramLM(tok.vocab_size, context=4, d_embed=8, d_hidden=16, seed=0)
        skip_unfinished(
            model.train,
            tok.encode(text),
            steps=20,
            batch_size=8,
            seed=0,
            log_every=20,
            verbose=False,
        )
        prompt = "the cat "
        out = skip_unfinished(model.generate, tok, prompt, 10, seed=2)
        self.assertTrue(out.startswith(prompt))
        self.assertEqual(len(out), len(prompt) + 10)


if __name__ == "__main__":
    unittest.main()
