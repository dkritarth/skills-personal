---
name: llm-harness
version: 0.2.0
description: When the user asks to test, benchmark or evaluate a prompt, agent or LLM pipeline.
allowed-tools: [Read, Grep, Glob, Bash, Write, Edit]
---

# LLM-Harness

Extend the project's evaluation suite if one exists.

## 1. Document intent and constraints

Read the target prompts, tool definitions, and pipeline code. Record three items:
- Task specification: expected output for the step.
- Variable inputs: dynamic variables passed into the prompt.
- Failure modes: concrete errors to catch, such as hallucinated JSON keys, dropped constraints, or unhandled edge cases.

## 2. Select grading strategies

Pick a grading strategy for each output format:

| Output format | Verification mode | Evaluation implementation |
|---------------|-------------------|---------------------------|
| Categorical or key-value | Exact or normalized match | String comparison, JSON schema validation |
| Code or query | Deterministic assertion | Syntax parsing, test suite execution, dry-run compile |
| Structured prose | Rubric matching | Criteria checklists, semantic embeddings, bounded assertion tests |

## 3. Build the test dataset

Create a JSONL or CSV fixture with at least:
- 10 standard baseline inputs.
- 5 boundary or edge cases (empty fields, max token lengths, special characters).
- 5 adversarial cases targeting known failure modes.

## 4. Run baseline and report

Run the harness against the current prompts. Record per-case passes and failures. Output a baseline accuracy summary table before changing any prompt.
