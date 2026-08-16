"""Run the model YOU wrote in workbook.py.

    python3 -m tiny_llm
    python3 -m tiny_llm --model count
    python3 -m tiny_llm --model neural --prompt "the cat " --tokens 80
"""

from __future__ import annotations

import argparse
import sys

from .workbook import CharTokenizer, CountBigramLM, NeuralNgramLM, load_corpus


def main() -> None:
    parser = argparse.ArgumentParser(description="Train and sample your tiny character LM.")
    parser.add_argument("--model", choices=("both", "count", "neural"), default="both")
    parser.add_argument("--prompt", default="the cat ")
    parser.add_argument("--tokens", type=int, default=120)
    parser.add_argument("--steps", type=int, default=400)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    try:
        text = load_corpus()
        tokenizer = CharTokenizer.from_text(text)
        ids = tokenizer.encode(text)

        print("Tiny character-level language model (your workbook.py)")
        print(f"  corpus chars : {len(text)}")
        print(f"  vocab size   : {tokenizer.vocab_size}")
        print(
            f"  vocab        : {''.join(tokenizer.itos[i] for i in range(tokenizer.vocab_size))!r}"
        )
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
    except NotImplementedError as exc:
        print("workbook.py still has a TODO:", exc, file=sys.stderr)
        print("Fill it in, then check:", file=sys.stderr)
        print("  python3 -m unittest tiny_llm.test_workbook -v", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
