# Tiny LLM (Python)

A **character-level language model** you can read in one sitting. It is not ChatGPT. It is the same *job* as ChatGPT, shrunk until every matrix fits on a page.

## What an LLM actually does

An LLM does not “know things” in a separate knowledge store. It repeatedly answers one question:

> Given the tokens so far, what is the probability of each possible next token?

Then it **samples** a token, appends it, and asks again.

```
prompt:  t h e   c a t   s
                 |---------|  context the model can see
                           v
                  scores for a, b, c, ... space, ...
                           v
                  sample "a"  →  "the cat sa"
                           v
                  repeat
```

That loop is the whole product. Training teaches the scores to match real text. Generation is sampling from those scores.

This folder trains two models on `corpus.txt`:

| Model | Context | How it stores patterns |
| --- | --- | --- |
| Count bigram | 1 character | A table of counts |
| Neural n-gram | 8 characters | A few numpy matrices (an MLP) |

A production GPT uses the same loop with subword tokens, a transformer instead of an MLP, and many orders of magnitude more data and parameters.

## Run it

From the repo root (needs `numpy`):

```bash
pip install -r tiny_llm/requirements.txt
python -m tiny_llm
```

Useful flags:

```bash
python -m tiny_llm --model neural --prompt "the cat " --tokens 80 --steps 400
python -m unittest tiny_llm.test_model
```

The count model is instant. The neural model prints a falling **loss** (average `-log p(true next character)`). Lower loss means the model is less surprised by the training text.

## How the two models work

### 1. Count bigram

For every pair of neighbors in the corpus, increment a cell:

```text
counts["t"]["h"] += 1     # because "the" contains t→h
counts["h"]["e"] += 1
```

To generate after `"t"`, turn that row into probabilities and sample. The model cannot remember `"the cat sat"` — only the last letter — so the output looks locally plausible and globally messy. That is the point: **context length matters**.

### 2. Neural n-gram

Look at the last 8 characters. Each character id becomes a learned vector (`embed`). Concatenate those vectors, run a small tanh hidden layer, and produce a score for every character in the vocab.

```text
ids[8]  →  embed lookup  →  flatten  →  Linear + tanh  →  Linear  →  softmax
```

Training is stochastic gradient descent on cross-entropy: push probability mass onto the character that actually came next. The backward pass is written out in `model.py` so you can see the gradients; real frameworks (PyTorch) do that automatically.

## What you would add to get closer to GPT

1. **Subword tokenizer** (BPE) instead of characters, so “sitting” is a few tokens, not seven.
2. **Self-attention** instead of “concat the last N embeddings”, so every token can look at any earlier token, not a fixed window of 8 characters.
3. **Many layers, heads, and parameters**, trained on a large corpus.
4. **Sampling tricks**: temperature (already here), top-k / top-p, and a stop token.

The files to read in order: `corpus.txt` → `model.py` (tokenizer, then `CountBigramLM`, then `NeuralNgramLM`) → `__main__.py`.
