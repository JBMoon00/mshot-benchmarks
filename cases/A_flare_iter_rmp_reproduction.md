# Case A: independent run of FLARE on the ITER 15 MA / 5.3 T n=3 RMP example

Purpose: before comparing any other code, check that FLARE, built and run by us from its public sources and public example
data, reproduces its own repository benchmark files and the published numbers. This case does **not** involve mshot.

## Inputs (all upstream, not copied here)
- FLARE repository (https://gitlab.com/hfrerichs/flare), `examples/database/ITER/15MA_5.3T/equi2d` (axisymmetric
  equilibrium, Q = 10, 15 MA, B_t = 5.3 T on axis, first wall and divertor targets) and
  `.../marsf/n3/xiXmax/Pr03_tfte1/45kAt` (n = 3 MARS-F plasma response, X-point-displacement phasing, 45 kAt).
- Reference outputs: FLARE repository `tests/benchmark/`.
- Paper: FLARE, arXiv:2402.05225 (Appendix A and Fig. 8).

## Setup
FLARE source snapshot at CHANGELOG release 1.4.5, GNU Fortran 14.2, run through its Python interface on one core of an
Intel Xeon Gold 6530 node (10 s for all checks). Test definitions follow `tests/analysis.f90` and `tests/bfield.f90`
(boundary loaded in cm, amplitude 45, phase 0).

## Results against the repository reference files (max absolute difference)

| Reference file | Result |
|---|---|
| `equi2d_test.dat` (psi_N, 128 x 128) | max 5.0e-14, median 1.2e-14 (FLARE's own test limit 1e-10) |
| `marsf_test.dat` (B_R, B_Z, B_phi at phi = 0, 128 x 128; reference holds amplitude 1) | relative max 5e-15, 1e-14, 5e-15 of the field maximum 1.0e-3 T; amplitude ratio 45.000000000000156 |
| `fieldline.dat` (1080 steps, Cartesian x, y, z) | positions: max 5.0e-14 m |
| `fieldline.dat`, arc-length column | **does not match**: max 1.9 m; 111.1118 m (ours) vs 109.2360 m (reference) at the end |
| `poincare_map.dat` (1024 points) | R, Z max 5.0e-14 m; theta 5e-12 deg; psi_N 5e-15 |
| `fourier_transform.dat` (n = 3, m <= 32, 4 resonances) | identical |
| `fluxsurf2d.dat` | q = 2.441864985314299 (ref 2.4418649853142989); current 12.950549367706 MA (ref 12.950549367705806); curve distance max 7e-14 m |
| `fluxsurf3d.nc` | not tried |

Verdict: **pass** for the field, the field-line positions, the Poincare map, the Fourier transform and the flux
surface. **Open:** the arc-length column. The reference column agrees to 6e-12 m with the older formula
(sum of R dphi), while the current FLARE source uses the three-dimensional arc length, and the FLARE CHANGELOG lists a
bug fix of the arc-length increment in release 1.4.3. The reference file therefore most likely predates that fix
(inference from the source and the CHANGELOG; not confirmed with the FLARE author).

## FLARE tolerance behaviour (our measurement, FLARE only)
- FLARE's own adaptive step (5th order, absolute tolerance 1e-7 m) differs from its own tighter reference run by a median
  of 2.2–2.5 mm after 40 toroidal turns on regular field lines. A sub-millimetre pointwise reference therefore does not exist at
  FLARE's default setting; this limits any pointwise comparison with another code.
- Global accuracy measure chi of FLARE paper Appendix A (Eq. A.1; our starting point (8.13, 0, 0) m is an assumption
  because the paper does not state it): for the 5th-order step, log10(chi) = -2.62, -3.35, -4.10 at tolerances 1e-5, 1e-6, 1e-7 m;
  for the 8th-order step -3.21, -3.88, -4.06. The reference fit itself has a residual of log10 = -4.07, which is a floor
  for chi. The paper's statement that the 8th-order step at 1e-5 equals the 5th-order step at 1e-7 is not reproduced in this
  setting (0.9 decades apart), but the starting point may differ.

## Footprint by FLARE (feeds case C)
Official procedure on the 601 x 351 target grid: see [C_footprint.md](C_footprint.md).

## Figures
- `figures/A_footprint_psimin_maps.png` — FLARE psi_min maps, inner and outer target, 45 and 60 kAt.
- `figures/A_poincare_S2_dense.png` — FLARE Poincare map at phi = 0 for 40 seeds, 1024 turns.
- `figures/A_S2_error_S3_connection.png` — FLARE position difference versus its tighter reference, and wall connection lengths.

## Caveats
- Single FLARE build; no second compiler.
- The chi comparison depends on the assumed starting point.
