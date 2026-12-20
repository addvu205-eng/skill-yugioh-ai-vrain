---
name: code-talker-alive
description: "Design resilient recovery pipelines with fallback paths, circuit breakers and hot swaps when dependencies fail."
---

# Code Talker Alive

## When to Use

Design resilient recovery pipelines with fallback paths, circuit breakers and hot swaps when dependencies fail.

## Steps

1. Map failure domains and select a fallback.
2. Define breaker transitions and a bounded recovery window.
3. Exercise failover and rollback under simulated outages.

## Hard Invariants

- Never route traffic to an unverified replacement.

## Proof Bar

Show successful failover and recovery without lost writes.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
