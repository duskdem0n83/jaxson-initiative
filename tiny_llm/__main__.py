"""Train the toy models and print generated text.

    python -m tiny_llm
    python -m tiny_llm --model count
    python -m tiny_llm --model neural --prompt "the cat " --tokens 80
"""

from __future__ import annotations

import argparse

from .model import CharTokenizer, CountBigramLM, NeuralNgramLM, load_corpus


def main() -> None:
    parser = argparse.ArgumentParser(description="Train and sample a tiny character LM.")
    parser.add_argument("--model", choices=("both", "count", "neural"), default="both")
    parser.add_argument("--prompt", default="the cat ")
    parser.add_argument("--tokens", type=int, default=120)
    parser.add_argument("--steps", type=int, default=400)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    text = load_corpus()
    tokenizer = CharTokenizer.from_text(text)
    ids = tokenizer.encode(text)

    print("Tiny character-level language model")
    print(f"  corpus chars : {len(text)}")
    print(f"  vocab size   : {tokenizer.vocab_size}")
    print(f"  vocab        : {''.join(tokenizer.itos[i] for i in range(tokenizer.vocab_size))!r}")
    print()

    if args.model in ("both", "count"):
        print("=== count bigram (looks at 1 previous character) ===")
        bigram = CountBigramLM(tokenizer.vocab_size)
        bigram.train(ids)
        print(bigram.generate(tokenizer, args.prompt, args.tokens, seed=args.seed))
        print()

    if args.model in ("both", "neural"):
        print("=== neural n-gram (looks at 8 previous characters) ===")
        neural = NeuralNgramLM(tokenizer.vocab_size, seed=args.seed)
        neural.train(ids, steps=args.steps, seed=args.seed)
        print(neural.generate(tokenizer, args.prompt, args.tokens, seed=args.seed))
        print()
        print("Same loop as a real LLM: predict next token, sample, append, repeat.")
        print("A GPT replaces this n-gram MLP with a transformer and trains on far more text.")


if __name__ == "__main__":
    main()
