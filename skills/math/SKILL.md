---
name: math
version: 0.2.0
description: When the user asks to check, verify or write up a proof or derivation.
license: MIT
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob]
---

# Math

Not for Lean or Coq proofs. Flag candidates for them instead.

## Process

### 1. Extract claims
Isolate mathematical assertions into a scratch file using the syntax expected by `scripts/sympy_verify.py`:

```text
CLAIM <id>: <lhs> <op> <rhs> [assuming <var><cmp><bound>, ...]
```

Supported comparison operators: `==`, `!=`, `>=`, `<=`, `>`, `<`.

Example:
```text
CLAIM 1: (x + y)**2 == x**2 + 2*x*y + y**2
CLAIM 2: exp(x) >= 1 + x assuming x > 0
```

### 2. Run verification
Execute the verification script:

```bash
python3 scripts/sympy_verify.py path/to/claims.txt
```

Interpret results:
- `PASS (proved)`: Symbolically confirmed by SymPy over the specified domain.
- `PASS (numeric only)`: Sampled points satisfied the condition, but no analytical proof was derived. Treat as supporting evidence, not strict formal proof.
- `FAIL`: A counterexample was identified. Output the counterexample values immediately.
- `UNVERIFIABLE`: Expression could not be evaluated by SymPy. Requires manual check.

### 3. Verify proof structure
Confirm that the proof follows standard sequential sections:
1. **Claim**: Clear theorem, lemma, or proposition statement.
2. **Assumptions**: Complete declaration of bounds, spaces, and initial conditions stated before the derivation begins.
3. **Proof**: Step-by-step argument with explicit references to established theorems.
4. **Where used**: Explicit mention of downstream theorems or application contexts relying on this lemma.
