# Filter exposure compensation

Correct metered exposure time for one or more photographic filters, including
neutral density, colored filters and polarizers. Add their effective exposure
compensations in stops before executing the program.

## Mathematics

Let t be the metered exposure time in seconds and n the total reduction
in stops.

- Exposure multiplier B = 2^n.
- Corrected exposure time = t × B seconds.

## Calling convention

| Register | Input | Units |
| --- | --- | --- |
| R0 | Metered exposure time | seconds |
| R1 | Total filter compensation | stops |

| Stack | Output |
| --- | --- |
| X | Corrected exposure time (seconds) |
| Y | Exposure multiplier (dimensionless) |
| Z, T | Unspecified |

Entry: label A (export `this`); return: RTN. Real mode, stack lift enabled.
No storage registers are modified. LAST X is modified; stack lift is enabled
on successful return. No flags are changed.

## Usage

1. Meter the subject without the filters at the intended aperture and ISO.
2. Add the stop ratings of all filters to be used.
3. Store the metered exposure time in seconds in R0 and the total stops in R1.
4. Execute the program and read the corrected exposure time from X.
5. Keep the metered aperture and ISO unchanged.

For film, apply any required reciprocity correction after filter and bellows
exposure corrections. Do not apply filter correction again if the meter reading
or working exposure value already accounts for the filters.

## Worked example

Stack a 6-stop and a 10-stop filter for a total of 16 stops. The unfiltered
meter reading is 1/125 second. Assuming the program is loaded at label A:

| Keystrokes | Purpose |
| --- | --- |
| `125 1/x STO 0` | Metered exposure time |
| `16 STO 1` | Total filter compensation |
| `GSB A` | Execute; X = 524.288 seconds |
| `R↓` | Display exposure multiplier: 65536 |

The corrected exposure is 8 minutes and 44.288 seconds, before any film
reciprocity correction. Use the actual assigned registers and entry label
if the program is relocated. Roll-down changes the stack order.

## Domain

Metered time must be positive and total stops nonnegative. Fractional stops
are supported. All intermediate and final values must be representable.
The caller validates inputs. Zero stops requires no correction.

The calculation assumes the supplied stop ratings accurately describe the
combined effective transmission of the filters. Colored-filter compensation
can depend on film spectral sensitivity and illumination; polarizer loss can
depend on orientation and scene. Use measured or appropriate manufacturer
values rather than assuming universal ratings. A filter factor B expressed
as a multiplier can be converted to stops using log2(B). Ordinary photographic ND filters are not necessarily safe
solar filters; use purpose-designed solar filtration for direct solar
photography outside totality.

## Reference examples

| Metered (s) | Total stops | Multiplier | Corrected (s) |
| --- | --- | --- | --- |
| 0.008 | 0 | 1 | 0.008 |
| 0.008 | 6 | 64 | 0.512 |
| 0.008 | 10 | 1024 | 8.192 |
| 0.008 | 16 | 65536 | 524.288 |
| 0.001 | 16 | 65536 | 65.536 |
| 1 | 16 | 65536 | 65536 |
| 1 | 1.5 | 2.828427125 | 2.828427125 |
| 0.008 | 2 | 4 | 0.032 |
| 0.008 | 8 | 256 | 2.048 |

These are mathematical reference results, not recorded calculator test runs.
