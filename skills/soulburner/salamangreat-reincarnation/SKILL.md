---
name: salamangreat-reincarnation
description: "Rebuild a deteriorated module from a clean implementation while preserving external contracts and compatibility."
---

# Salamangreat Reincarnation

## When to Use

Rebuild a deteriorated module from a clean implementation while preserving external contracts and compatibility.

## Steps

1. Inventory public interfaces and capture characterization tests.
2. Implement a replacement behind the existing interface.
3. Compare outputs and migrate through a reversible switch.

## Hard Invariants

- Preserve observable contracts including errors and data formats.

## Proof Bar

Run contract tests against both implementations.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
