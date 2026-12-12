# Scaled power function

## Mathematics

`a × x^p`

## Calling convention

- Inputs: R0: x; R1: scale a; R2: exponent p.
- Output: X. Other stack levels are unspecified.
- Entry: label A (export `this`); return: RTN.
- Real mode, stack lift enabled. No storage registers are modified.

## Domain

Use positive x for arbitrary real p. Intermediate and final results must be representable.

## Reference examples

x=2, a=3, p=4 → 48; x=4, a=2, p=0.5 → 4

These are mathematical reference results, not recorded calculator test runs.
