---
name: trickstar-gig
description: "Optimize measured performance incrementally across query counts, allocations, bundle size and cold starts."
---

# Trickstar Gig

## When to Use

Optimize measured performance incrementally across query counts, allocations, bundle size and cold starts.

## Steps

1. Record a representative baseline and variance.
2. Apply one optimization and benchmark it independently.
3. Keep measured improvements and check cumulative effects.

## Hard Invariants

- Reject changes that violate correctness or resource budgets.

## Proof Bar

Report comparable before and after measurements per change.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
