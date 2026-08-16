# Build a tiny LLM yourself

You write the model. This folder is a workbook, not a finished demo.

An LLM is a **next-token predictor**: score every possible next token, sample one, append it, repeat. You will implement that loop twice — once with a count table, once with a tiny neural net.

## Files

| File | What you do |
| --- | --- |
| **`workbook.py`** | **Edit this.** Each `raise NotImplementedError` is one exercise. |
| `test_workbook.py` | Run after each exercise. Skips unfinished work, fails if your code is wrong. |
| `corpus.txt` | Training text (already written). |
| `solution.py` | Answers. Open only after you have tried. |

## Setup

```bash
pip install -r tiny_llm/requirements.txt
```

Work from the **repo root** so `tiny_llm` imports.

## Exercises

Do them in order. After each one, run the matching test class.

### 1. Tokenizer — characters to integers

Neural nets want ids, not letters. Vocab = sorted unique characters in the corpus, plus `"?"` for unknowns.

```bash
python3 -m unittest tiny_llm.test_workbook.Exercise1Tokenizer -v
```

### 2. Softmax — scores to probabilities

`p_i = exp(z_i / T) / sum exp(z_j / T)`. Subtract the max before `exp` so it does not overflow.

```bash
python3 -m unittest tiny_llm.test_workbook.Exercise2Softmax -v
```

### 3. Count bigram — the simplest language model

`counts[prev][next] += 1`, then normalize the row. This already predicts the next character. It only remembers **one** letter of context.

```bash
python3 -m unittest tiny_llm.test_workbook.Exercise3CountBigram -v
```

### 4. Generate — the LLM loop

Encode prompt → sample next id from `P(next | last id)` → append → repeat → decode.

```bash
python3 -m unittest tiny_llm.test_workbook.Exercise4GenerateBigram -v
python3 -m tiny_llm --model count
```

### 5. Neural forward pass

Look at 8 characters: embed → flatten → Linear + tanh → Linear → logits.

```bash
python3 -m unittest tiny_llm.test_workbook.Exercise5Forward -v
```

### 6–7. Backward, loss, SGD

Same training objective as GPT: minimize `-log p(true next character)`. Fill in `_backward`, `loss_and_grad`, and the `param -= lr * grad` update.

```bash
python3 -m unittest tiny_llm.test_workbook.Exercise6and7Train -v
```

Loss should fall. If it does not, a gradient or the SGD sign is wrong.

### 8. Neural generate

Same loop as exercise 4, but the scores come from `_forward` on a window of 8 ids.

```bash
python3 -m unittest tiny_llm.test_workbook.Exercise8GenerateNeural -v
python3 -m tiny_llm --model neural
```

## All tests

```bash
python3 -m unittest tiny_llm.test_workbook -v
```

Unfinished exercises **skip**. Finished ones **pass** or **fail**.

## How this relates to GPT

You already have the product: predict, sample, append. A production LLM swaps characters for subword tokens (BPE), swaps the n-gram MLP for a transformer (self-attention over a long context), and trains on much more text.

## For the Jaxson app

This LLM workbook is optional background. The model your product needs is in **`adaptive_ai/`**: estimate what a child knows, then pick the next practice (Epic E5 learning paths).
