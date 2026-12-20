---
name: personal-spoofing
description: "Make tests deterministic with controlled clocks, network doubles, mocks and reproducible fault injection."
---

# Personal Spoofing

## When to Use

Make tests deterministic with controlled clocks, network doubles, mocks and reproducible fault injection.

## Steps

1. Identify nondeterministic dependencies.
2. Inject controlled substitutes at explicit seams.
3. Run repeated tests with fixed seeds and failure schedules.

## Hard Invariants

- Keep doubles faithful to documented contracts.

## Proof Bar

Demonstrate repeatable results and a contract check for doubles.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
