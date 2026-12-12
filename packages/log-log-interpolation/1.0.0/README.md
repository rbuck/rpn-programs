# Log-log interpolation

## Mathematics

`exp(ln(y0) + (ln(x)-ln(x0))/(ln(x1)-ln(x0)) × (ln(y1)-ln(y0)))`

## Calling convention

- Inputs: R0: x; R1: x0; R2: y0; R3: x1; R4: y1.
- Output: X. Other stack levels are unspecified.
- Entry: label A (export `this`); return: RTN.
- Real mode, stack lift enabled. No storage registers are modified.

## Domain

All inputs positive; x0 < x1; x0 ≤ x ≤ x1. Logarithmic interval must not round to zero. Caller validates inputs and handles exact endpoints if needed.

## Reference examples

x=10, x0=1, y0=2, x1=100, y1=20000 → 200 (within calculator rounding).

These are mathematical reference results, not recorded calculator test runs.
