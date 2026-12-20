---
name: rokket-reload
description: "Replace brittle patches with a minimal clean module when repeated local fixes produce regressions."
---

# Rokket Reload

## When to Use

Replace brittle patches with a minimal clean module when repeated local fixes produce regressions.

## Steps

1. List patch interactions and isolate the unstable core.
2. Specify the minimal behavior and implement it directly.
3. Replace the patched core and run regression tests.

## Hard Invariants

- Retain necessary compatibility behavior.

## Proof Bar

Demonstrate the original failures no longer reproduce.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
