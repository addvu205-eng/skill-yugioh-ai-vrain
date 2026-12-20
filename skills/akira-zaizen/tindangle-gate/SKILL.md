---
name: tindangle-gate
description: "Enforce least privilege through sandbox boundaries, secret isolation and explicit access-control gates."
---

# Tindangle Gate

## When to Use

Enforce least privilege through sandbox boundaries, secret isolation and explicit access-control gates.

## Steps

1. Inventory required capabilities and sensitive resources.
2. Grant only the permissions needed for each operation.
3. Test denied access and audit permitted operations.

## Hard Invariants

- Never expose secrets in logs or grant ambient privileges.

## Proof Bar

Demonstrate allowed and denied operations in the sandbox.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
