# Adjust exposure value for sensitivity and compensation

## Mathematics

`EV = EV0 + log2(ISO1 / ISO0) - C - F`

Positive C requests more exposure; negative C requests less. F is the sum of filter losses expressed in stops, not a linear filter factor. Do not compensate again for filters already included in the meter reading. The caller must initialize every input register, including zero compensation.

## Calling convention

| Register | Input |
| --- | --- |
| R0 | EV0: Original exposure value |
| R1 | ISO0: Reference ISO (positive; normally 100) |
| R2 | ISO1: Film ISO (positive; normally 100) |
| R3 | C: Signed exposure compensation in stops (normally 0) |
| R4 | F: Total filter compensation in stops (nonnegative; normally 0) |

- Output: X: Working exposure value (EV). Other stack levels are unspecified.
- Entry: label A (export `this`); return: RTN.
- Real mode, stack lift enabled. No storage registers are modified. LAST X is modified.
- No scratch registers or dependencies. Relocatable; use assigned registers and label after linking.

## Domain

The caller validates the input domain above. All inputs, intermediate values and results must be representable. No photographic rounding, bellows correction or reciprocity correction is performed.

## Reference examples

| EV0 | ISO0 | ISO1 | C | F | X |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 100 | 100 | 0 | 0 | 8 |
| 8 | 100 | 400 | 0 | 0 | 10 |
| 14 | 100 | 400 | 2 | 3 | 11 |
| 8 | 100 | 50 | -1 | 0.5 | 7.5 |
| 8 | 200 | 100 | 0 | 16 | -9 |
| 8 | 100 | 125 | 0 | 0 | 8.321928095 |

These are mathematical reference results, not recorded calculator test runs.
