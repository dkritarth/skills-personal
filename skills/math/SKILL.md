---
name: math
version: 0.2.0
description: When the user asks to check, verify or write up a proof or derivation.
license: MIT
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob]
---

# Math

Do not use this skill for Lean or Coq proofs. Flag candidates for those tools instead.

## 1. Extract claims

Write mathematical assertions to a scratch file in the syntax for `scripts/sympy_verify.py`:

```text
CLAIM <id>: <lhs> <op> <rhs> [assuming <var><cmp><bound>, ...]
```

Supported operators: `==`, `!=`, `>=`, `<=`, `>`, `<`.

```text
CLAIM 1: (x + y)**2 == x**2 + 2*x*y + y**2
CLAIM 2: exp(x) >= 1 + x assuming x > 0
```

## 2. Run verification

Run:

```bash
python3 scripts/sympy_verify.py path/to/claims.txt
```

Read each status:
- `PASS (proved)`: SymPy proved the claim symbolically over the specified domain.
- `PASS (numeric only)`: Sampled points passed, with no analytical proof. Treat as evidence, not proof.
- `FAIL`: SymPy found a counterexample. Output the counterexample values immediately.
- `UNVERIFIABLE`: SymPy could not evaluate the expression. Check it manually.

## 3. Check proof structure

Confirm the proof contains these four sections in order:
1. Claim: clear theorem, lemma, or proposition statement.
2. Assumptions: all bounds, spaces, and initial conditions before the derivation.
3. Proof: step-by-step argument citing established theorems.
4. Where used: downstream theorems or applications relying on the result.
