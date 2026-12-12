# Calculate exposure time from exposure value and aperture

## Mathematics

`t = N² / 2^EV`

At fixed EV, increasing the f-number increases exposure time.

## Calling convention

| Register | Input |
| --- | --- |
| R0 | EV: Working exposure value |
| R1 | N: Aperture (positive f-number) |

- Output: X: Exposure time in seconds. Other stack levels are unspecified.
- Entry: label A (export `this`); return: RTN.
- Real mode, stack lift enabled. No storage registers are modified. LAST X is modified.
- No scratch registers or dependencies. Relocatable; use assigned registers and label after linking.

## Domain

The caller validates the input domain above. All inputs, intermediate values and results must be representable. No photographic rounding, bellows correction or reciprocity correction is performed.

## Reference examples

| EV | N | X |
| ---: | ---: | ---: |
| 10 | 16 | 0.25 |
| 10 | 8 | 0.0625 |
| 0 | 1 | 1 |
| -1 | 2 | 8 |
| 10.5 | 16 | 0.1767766953 |

These are mathematical reference results, not recorded calculator test runs.
