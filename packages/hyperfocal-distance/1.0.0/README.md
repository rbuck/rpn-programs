# Hyperfocal distance

Hyperfocal distance is the closest distance at which you can focus your lens while keeping distant objects, including those at infinity, acceptably sharp. When you focus at this distance, everything from approximately half that distance to infinity appears acceptably sharp. This is useful in landscape photography when both foreground and distant scenery matter.

Acceptably sharp does not mean perfectly sharp. Only the focused plane is geometrically in focus. The circle of confusion is the largest blur spot on the film or sensor that you are willing to accept as sharp in the final image. Choose it according to enlargement, viewing distance and desired sharpness; smaller values impose stricter requirements.

## Mathematics

Let f be focal length in millimeters, N the f-number and c the circle of confusion in millimeters.

- Hyperfocal distance H = (f^2/(N × c) + f)/1000 meters.
- Near limit when focused at H = H/2 meters.

Distances are measured from the object-side principal plane in the thin-lens model.

## Calling convention

| Register | Input | Units |
| --- | --- | --- |
| R0 | Focal length | mm |
| R1 | Aperture | f-number |
| R2 | Circle of confusion | mm |

| Stack | Output |
| --- | --- |
| X | Hyperfocal distance (meters) |
| Y | Near depth-of-field limit (meters) |
| Z, T | Unspecified |

Entry: label A (export `this`); return: RTN. Real mode, stack lift enabled. All input registers are preserved; no scratch registers. LAST X is modified.

## Usage

For a 150 mm lens at f/22 with an illustrative circle of confusion of 0.1 mm:

`150 STO 0`, `22 STO 1`, `0.1 STO 2`, `GSB A`.

Focus at approximately 10.3773 meters. Roll down to see the near limit, approximately 5.18864 meters. Infinity is at the acceptable-sharpness boundary, not perfectly focused. Use the actual assigned registers and entry label if relocated.

## Domain

All inputs must be positive and intermediate and final values representable. The caller validates inputs. Conventional thin-lens geometry, no tilt or swing, geometric blur only; diffraction, aberrations and lens-specific pupil geometry are not modeled. No circle-of-confusion value is universally appropriate. The illustrative value above is not a mandatory large-format standard.

## Reference examples

| Focal length (mm) | Aperture | Circle of confusion (mm) | Hyperfocal (m) | Near limit (m) |
| --- | --- | --- | --- | --- |
| 150 | 22 | 0.1 | 10.377272727 | 5.188636364 |
| 150 | 16 | 0.1 | 14.2125 | 7.10625 |
| 90 | 22 | 0.1 | 3.771818182 | 1.885909091 |
| 50 | 8 | 0.03 | 10.466666667 | 5.233333333 |
| 150 | 22 | 0.05 | 20.604545455 | 10.302272727 |

These are mathematical reference results, not recorded calculator test runs.

## Circle of confusion

The circle of confusion (CoC) is the maximum diameter of a blurred
point on the film or sensor that is considered acceptably sharp in
the final photograph.

The circle of confusion is primarily determined by the image format,
enlargement ratio, intended viewing distance, and desired standard
of sharpness. It is not a property of an individual lens.

### Reference values

| Film or sensor format | Conventional CoC (mm) |
| --- | ---: |
| Micro Four Thirds | 0.015 |
| APS-C (Canon) | 0.019 |
| APS-C (Nikon, Fujifilm, Sony) | 0.020 |
| 35 mm / full-frame digital | 0.030 |
| Medium format 6×4.5 | 0.045 |
| Medium format 6×6 | 0.045 |
| Medium format 6×7 | 0.060 |
| Medium format 6×9 | 0.070 |
| Large format 4×5 | 0.100 |
| Large format 5×7 | 0.150 |
| Large format 8×10 | 0.200 |

### Selecting a sharpness criterion

The values above are conventional guidelines, not fixed optical
constants or mandatory standards. Smaller values impose more
demanding sharpness requirements and result in greater hyperfocal
distances and shallower calculated depth of field.

For example, a large format photographer using 4×5 film might
select one of the following values:

| Sharpness criterion | CoC (mm) |
| --- | ---: |
| Conventional | 0.100 |
| Moderately demanding | 0.075 |
| Demanding | 0.050 |
| Very demanding | 0.025 |

Large prints, close viewing distances, and critical landscape
photography may warrant smaller circles of confusion.

The same circle of confusion may be used for different focal
lengths when the image format and desired sharpness criterion
remain unchanged.
