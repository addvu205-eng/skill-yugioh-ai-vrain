---
name: anti-glare-shield
description: "Threat model untrusted inputs and harden security boundaries against adversarial requests and injection."
---

# Anti-Glare Shield

## When to Use

Threat model untrusted inputs and harden security boundaries against adversarial requests and injection.

## Steps

1. Identify assets, trust boundaries and attacker capabilities.
2. Test malicious inputs in an authorized local environment.
3. Enforce validation and authorization at each boundary.

## Hard Invariants

- Avoid logging secrets or expanding privileges.

## Proof Bar

Show rejection tests for each identified threat.

## Gotchas

- Record unavailable evidence and avoid claiming unverified results.
