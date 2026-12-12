# Bellows exposure compensation

Correct metered exposure time for the additional bellows extension required
when focusing a view camera closer than infinity. Suitable for cameras with
centimeter rail scales and lenses specified in millimeters.

## Mathematics

Let t be metered exposure in seconds, f the focal length in millimeters,
and d the additional extension from infinity focus in centimeters.

- Bellows factor B = (1 + 10d/f)^2.
- Additional exposure S = ln(B)/ln(2) stops.
- Corrected exposure time = t × B seconds.

## Calling convention

| Register | Input | Units |
| --- | --- | --- |
| R0 | Metered exposure time | seconds |
| R1 | Lens focal length | millimeters |
| R2 | Additional extension from infinity | centimeters |

| Stack | Output |
| --- | --- |
| X | Corrected exposure time (seconds) |
| Y | Additional exposure (stops) |
| Z | Bellows factor |
| T | Unspecified |

Entry: label A (export `this`); return: RTN. Real mode, stack lift enabled.
R0–R2 are preserved. R3 is overwritten with the bellows factor. LAST X is
modified; stack lift is enabled on successful return. No flags are changed.

## Usage

1. Focus the lens at infinity and record the rail position.
2. Focus on the subject and measure the increase in lens-to-film separation
   in centimeters. If both standards move, account for both movements.
3. Meter the subject at the intended aperture.
4. Store the metered time, focal length and additional extension in R0–R2.
5. Execute the program. Read the corrected shutter time from X. Keep the
   metered aperture unchanged.
6. Apply any film reciprocity correction to the corrected time, not the
   original metered time.

## Worked example

A 150 mm lens requires 7.5 cm of additional extension. The meter indicates
4 seconds. Assuming the program is loaded at label A:

| Keystrokes | Purpose |
| --- | --- |
| `4 STO 0` | Metered time |
| `150 STO 1` | Focal length |
| `7.5 STO 2` | Additional extension |
| `GSB A` | Execute; X = 9 seconds |
| `R↓` | Display additional exposure: approximately 1.169925 stops |
| `R↓` | Display bellows factor: 2.25 |

Use the actual assigned registers and entry label if the program is relocated.
Roll-down changes the stack order.

## Domain

Metered time and focal length must be positive; additional extension must be
nonnegative. All intermediate and final values must be representable.
The caller validates inputs. Zero extension requires no compensation.

This conventional optical approximation assumes axial focusing, unchanged lens
configuration and approximately unity pupil magnification. Significant tilt,
swing or asymmetric lens designs may require a more detailed optical model.
Do not apply this correction again if metering already accounts for bellows
extension (for example, metering at the film plane).

## Reference examples

| Focal length (mm) | Extension (cm) | Metered (s) | Factor | Stops | Corrected (s) |
| --- | --- | --- | --- | --- | --- |
| 150 | 0 | 4 | 1 | 0 | 4 |
| 150 | 7.5 | 4 | 2.25 | 1.169925 | 9 |
| 150 | 15 | 4 | 4 | 2 | 16 |
| 210 | 10.5 | 10 | 2.25 | 1.169925 | 22.5 |
| 300 | 30 | 30 | 4 | 2 | 120 |
| 90 | 3 | 9 | 1.777778 | 0.830075 | 16 |

These are mathematical reference results, not recorded calculator test runs.

## References

The exposure correction is based on the conventional bellows exposure
factor, expressed as the square of the ratio of the image distance to
the lens focal length.

By measuring additional bellows extension relative to infinity focus,
the photographer avoids having to determine the absolute position of
the lens's rear principal plane.

- [Bellows Exposure Compensation](https://people.umass.edu/~rbhome/bellows15.pdf).
  Mathematical background for bellows exposure correction.

- [Large Format Photography](https://www.largeformatphotography.info/).
  Practical information on view camera operation and exposure compensation.

### Related literature

- Merklinger, Harold M. *Focusing the View Camera: A Scientific Way
  to Focus the View Camera and Estimate Depth of Field*.
  [Author's website](https://www.trenholm.org/hmmerk/).

  A complementary reference on view camera optical geometry, focusing,
  and camera movements. The exposure compensation equation implemented
  by this program is not specifically attributed to this work.
