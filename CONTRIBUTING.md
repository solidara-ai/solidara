# Contributing

This is a set of specifications before it is a project. Small, boring, verifiable
changes are welcome. Marketing is not.

## Rules

1. **No private encoding.** Any format proposal must be readable by a human with a
   text editor and a hash function.
2. **No vendor lock-in.** A change that makes export harder is rejected by default.
3. **Prove it.** A spec change needs a matching example file and, where relevant, a
   verifier test.
4. **No coin, no token.** Proposals that introduce financial instruments are out of scope.
5. **Say where knowledge came from.** Every memory field must keep `source.kind`.

## How to propose

- Open an issue with the words `RFC:` in the title.
- Include: the problem, the smallest change that fixes it, and what breaks if we do nothing.
- Version bumps are `0.x` until two independent implementations agree.

## Verifying a record before you trust it

```bash
python3 verifier/verify.py examples/records.sample.json
```

If it prints `N verified, 0 failed`, the documents are byte-identical to what was sealed.
That is all it proves — existence and integrity, not honesty.
