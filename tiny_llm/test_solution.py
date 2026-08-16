"""Sanity checks for the reference solution (not the file you should edit)."""

from __future__ import annotations

import unittest

import numpy as np

from tiny_llm.solution import (
    CharTokenizer,
    CountBigramLM,
    NeuralNgramLM,
    load_corpus,
    softmax,
)


class TokenizerTests(unittest.TestCase):
    def test_roundtrip(self) -> None:
        tok = CharTokenizer.from_text("ab")
        self.assertEqual(tok.decode(tok.encode("ba")), "ba")

    def test_unknown_becomes_question_mark(self) -> None:
        tok = CharTokenizer.from_text("a")
        self.assertEqual(tok.decode(tok.encode("z")), "?")


class SoftmaxTests(unittest.TestCase):
    def test_rows_sum_to_one(self) -> None:
        probs = softmax(np.array([[1.0, 2.0, 3.0], [0.0, 0.0, 0.0]]))
        np.testing.assert_allclose(probs.sum(axis=-1), [1.0, 1.0], atol=1e-6)


class CountBigramTests(unittest.TestCase):
    def test_learns_deterministic_pair(self) -> None:
        tok = CharTokenizer.from_text("ab")
        model = CountBigramLM(tok.vocab_size)
        model.train(tok.encode("ab" * 40))
        a_id = tok.stoi["a"]
        b_id = tok.stoi["b"]
        self.assertGreater(model.probs(a_id)[b_id], 0.9)

    def test_generate_length(self) -> None:
        text = load_corpus()
        tok = CharTokenizer.from_text(text)
        model = CountBigramLM(tok.vocab_size)
        model.train(tok.encode(text))
        out = model.generate(tok, "the ", n_tokens=20, seed=1)
        self.assertEqual(len(out), len("the ") + 20)


class NeuralNgramTests(unittest.TestCase):
    def test_loss_falls_on_tiny_corpus(self) -> None:
        text = "the cat sat on the mat. " * 20
        tok = CharTokenizer.from_text(text)
        model = NeuralNgramLM(tok.vocab_size, context=4, d_embed=8, d_hidden=16, seed=0)
        history = model.train(
            tok.encode(text), steps=80, batch_size=16, lr=0.5, seed=0, log_every=80, verbose=False
        )
        self.assertLess(history[-1], history[0])

    def test_generate_keeps_prompt(self) -> None:
        text = load_corpus()
        tok = CharTokenizer.from_text(text)
        model = NeuralNgramLM(tok.vocab_size, context=4, d_embed=8, d_hidden=16, seed=0)
        model.train(tok.encode(text), steps=20, batch_size=8, seed=0, log_every=20, verbose=False)
        prompt = "the cat "
        out = model.generate(tok, prompt, n_tokens=10, seed=2)
        self.assertTrue(out.startswith(prompt))
        self.assertEqual(len(out), len(prompt) + 10)


if __name__ == "__main__":
    unittest.main()
