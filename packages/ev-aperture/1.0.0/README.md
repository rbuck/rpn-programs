# Calculate aperture from exposure value and time

## Mathematics

`N = sqrt(t × 2^EV)`

At fixed EV, increasing exposure time increases the f-number.

## Calling convention

| Register | Input |
| --- | --- |
| R0 | EV: Working exposure value |
| R1 | t: Exposure time (positive seconds) |

- Output: X: Aperture (f-number). Other stack levels are unspecified.
- Entry: label A (export `this`); return: RTN.
- Real mode, stack lift enabled. No storage registers are modified. LAST X is modified.
- No scratch registers or dependencies. Relocatable; use assigned registers and label after linking.

## Domain

The caller validates the input domain above. All inputs, intermediate values and results must be representable. No photographic rounding, bellows correction or reciprocity correction is performed.

## Reference examples

| EV | t | X |
| ---: | ---: | ---: |
| 10 | 0.25 | 16 |
| 10 | 0.125 | 11.3137085 |
| 0 | 1 | 1 |
| -1 | 8 | 2 |
| 10.5 | 0.25 | 19.02731384 |

These are mathematical reference results, not recorded calculator test runs.
