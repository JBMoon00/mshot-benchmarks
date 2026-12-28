# Case C: divertor-target magnetic footprint, ITER n=3 RMP

## Quantity
For every node of a grid on the divertor target (601 toroidal x 351 poloidal nodes, 0–70 cm from the strike point
along the target, one 120-degree period), a field line is followed in both directions. psi_min is the minimum of the
axisymmetric psi_N along the line; the footprint is where lines reach psi_N < 1. d_max is the largest distance from the
strike point at which a footprint exists.

Definitions used (both reported):
1. **psi_min < 1 rule** (published definition): per toroidal column, the crossing of psi_min = 1 along the target,
   linearly interpolated; maximum over columns.
2. **FLARE code rule** (`footprint_parameters`): the transition Lpt > 1 to Lpt < 1 (poloidal turns of the two directions added),
   interpolated; maximum over columns.
Lines stop at the first wall or after 1000 m. FLARE normalises psi_N at the X-point.

## Inputs (all upstream)
FLARE repository `examples/database/ITER/15MA_5.3T/` (equilibrium and MARS-F n = 3 response at 45 kAt); target grid from FLARE
(`equi2d_footprint_grid`, official example parameters); reference values from the papers (see README). The MARS-F response was converted to mshot's input table format with a small conversion script.
60 kAt = the 45 kAt response times 60/45 in **both** codes.

## Results

d_max in cm (grid spacing 0.2 cm):

| Target, current | Published | FLARE, psi_min = 1 crossing | FLARE, Lpt > 1 | mshot standard, psi_min = 1 | mshot standard, Lpt > 1 |
|---|---|---|---|---|---|
| inner 45 kAt | 17.6 | 17.61 | 17.40 | 17.58 | 17.20 |
| outer 45 kAt | 30.6 | 30.62 | 30.60 | 30.60 | 30.60 |
| inner 60 kAt | 24.9 | 24.88 | 20.60 | 24.42 | 20.60 |
| outer 60 kAt | 52.7 | 52.71 | 52.60 | 53.01 | 52.80 |

Minimum psi_N on the outer target at 45 kAt: FLARE 0.95842; published 0.958 (FLARE paper, Fig. 8 caption).

Pass/fail (criteria fixed before the runs):
- **F1, FLARE vs published, within 10 %:** pass (all four values within 0.1 cm with the psi_min rule). With FLARE's own Lpt rule
  inner 60 kAt is 20.6 vs 24.9 cm (17 % low) — a definition difference, not a numerical one.
- **F2, mshot vs FLARE, d_max within 1 cm:** pass (largest difference 0.46 cm, inner 60 kAt).
- **F2 map statistics (outer 45 kAt, 210,951 nodes, mshot standard):** median |delta psi_min| 1.0e-5 (criterion 0.005), 95th percentile 7e-4,
  maximum 4e-2; node classification agrees for 98.9 % (criterion 97 %); the "psi_min < 1" test agrees for 99.85 %, "Lpt > 1" for 99.77 %.
  Disagreements concentrate on the chaotic boundary line (lines near the 1000 m cap or near the wall). These statistics were not
  computed for the other three cases.
- **Tolerance sensitivity (mshot, outer 45 kAt):** d_max 30.60 cm (standard) and 30.80 cm (fine): one grid cell. Node-wise, standard vs
  fine agree for 99.84 % of the "psi_min < 1" decisions and 99.15 % of the connection classes. FLARE's own tolerance ladder was not run for the footprint.

## Not claimed / caveats
- 60 kAt uses a linearly scaled 45 kAt response (see README).
- The wall is a polygon in mshot and a B-spline in FLARE (target nodes differ by up to 1.5e-6 m).
- The footprint feature was released in mshot 1.8; these results come from the development copy that became 1.8 (the released build reproduces them on the 756-node check).
- Published inner-45 and 60 kAt values are quoted from Nucl. Fusion 64, 076035 and were not re-checked against the paper text here.
- Performance: only the raw single-core timing in the README (not equal-error). No speed-up is claimed.
- Disagreement of per-node fates in marginal cases is expected for chaotic lines; only map statistics and d_max are compared.

## Hardware and cost
FLARE footprint of one target and current: 16 single-core processes, about 3.2–4 minutes each (node shared with other jobs).
mshot standard footprint: 6 cores, 151 s (outer), 110 s (inner) at 45 kAt. Not comparable timings (see README).

## Figures
`figures/mshot_footprint_{outer,inner}_45kAt.png`, `figures/mshot_footprint_{outer,inner}_60kAt_linscaled.png` (mshot standard);
FLARE maps in `figures/A_footprint_psimin_maps.png`. Left panel: minimum psi_N (white line psi_min = 1, red lines d_max);
right panel: connection length.
