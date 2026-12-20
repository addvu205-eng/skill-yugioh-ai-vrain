---
name: sunavalon-luxuriance
description: "Design fault-absorbing services with backpressure, idempotency, rate limits and graceful degradation under overload."
---

# Sunavalon Luxuriance

## When to Use

Design fault-absorbing services with backpressure, idempotency, rate limits and graceful degradation under overload.

## Steps

1. Identify overload signals and retry behavior.
2. Bound queues and implement idempotent request handling.
3. Exercise saturation and recovery with controlled traffic.

## Hard Invariants

- Prevent unbounded retries and resource growth.

## Proof Bar

Show bounded resource use and recovery under overload.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
