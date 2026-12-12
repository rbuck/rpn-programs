# Calculate exposure value from aperture and time

## Mathematics

`EV = log2(N² / t)`

The result is EV at ISO 100 only when the supplied pair was measured at ISO 100.

## Calling convention

| Register | Input |
| --- | --- |
| R0 | N: Aperture (positive f-number) |
| R1 | t: Exposure time (positive seconds) |

- Output: X: Exposure value (EV). Other stack levels are unspecified.
- Entry: label A (export `this`); return: RTN.
- Real mode, stack lift enabled. No storage registers are modified. LAST X is modified.
- No scratch registers or dependencies. Relocatable; use assigned registers and label after linking.

## Domain

The caller validates the input domain above. All inputs, intermediate values and results must be representable. No photographic rounding, bellows correction or reciprocity correction is performed.

## Reference examples

| N | t | X |
| ---: | ---: | ---: |
| 16 | 1 | 8 |
| 8 | 0.0625 | 10 |
| 2 | 8 | -1 |
| 1 | 1 | 0 |
| 5.6 | 0.03 | 10.02974734 |

These are mathematical reference results, not recorded calculator test runs.
