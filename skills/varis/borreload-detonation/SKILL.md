---
name: borreload-detonation
description: "Remove dead code, redundant abstractions and unnecessary dependencies through behavior-preserving subtraction."
---

# Borreload Detonation

## When to Use

Remove dead code, redundant abstractions and unnecessary dependencies through behavior-preserving subtraction.

## Steps

1. Measure the current module size and dependency count.
2. Identify unreachable paths and verify reference removal.
3. Delete in small batches and rerun regression tests.

## Hard Invariants

- Treat a 50 percent reduction as a target only when evidence permits.

## Proof Bar

Report before and after size with passing regression tests.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
