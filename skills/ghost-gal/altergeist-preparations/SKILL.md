---
name: altergeist-preparations
description: "Diagnose elusive bugs using targeted observability, structured logs and minimal reproductions to intercept root causes."
---

# Altergeist Preparations

## When to Use

Diagnose elusive bugs using targeted observability, structured logs and minimal reproductions to intercept root causes.

## Steps

1. Capture a minimal failing reproduction.
2. Add narrowly scoped logs at suspected boundaries.
3. Trace the first divergence and verify the cause with a test.

## Hard Invariants

- Exclude secrets and remove temporary instrumentation after diagnosis.

## Proof Bar

Provide a failing then passing regression test.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
