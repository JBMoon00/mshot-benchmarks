# mshot-benchmarks

Benchmark **results** for the field-line / guiding-centre tool **mshot**, on **public** inputs only.

> This repository collects benchmark results and timings of mshot on public inputs. mshot settings are reported as
> "mshot standard" (default settings) and "mshot fine" (a finer setting).
> Upstream input files, FLARE source code and FLARE output files are not copied here: every case links to the
> upstream source (see [REPRODUCE.md](REPRODUCE.md)).

![mshot examples: field-line tracing, footprint maps and guiding-centre orbits](gallery/fig5_overview_2x2.png)

<table>
<tr>
<td width="50%"><img src="gallery/fig1_flt_poincare_rmp.png" alt="Field-line Poincare map, ITER n=3 RMP"><br><sub>Field-line tracing: ITER with an n=3 perturbation (islands and stochastic edge)</sub></td>
<td width="50%"><img src="gallery/fig2_footprint_maps.png" alt="Divertor footprint maps"><br><sub>Divertor-target footprint maps</sub></td>
</tr>
<tr>
<td width="50%"><img src="gallery/fig3_gc_iter_alpha_orbits.png" alt="Guiding-centre alpha orbits in ITER"><br><sub>Guiding-centre orbits of 3.5 MeV alphas in ITER</sub></td>
<td width="50%"><img src="gallery/fig4_gc_qa_stellarator.png" alt="Guiding-centre alphas in a QA stellarator"><br><sub>Guiding-centre alphas in a quasi-axisymmetric stellarator</sub></td>
</tr>
</table>

Details and input provenance: [example gallery](GALLERY.md).

## Cases

| Case | What | Reference | Status | Page |
|---|---|---|---|---|
| A | Independent run of FLARE itself on the ITER 15 MA / 5.3 T n=3 RMP example, compared with FLARE's own repository benchmark files | FLARE repository `tests/benchmark/`, FLARE paper (arXiv:2402.05225) | **Passed** for 6 of 7 reference files and the field-line positions; 1 column (arc length) differs, probable stale reference; 1 file not tried | [cases/A_flare_iter_rmp_reproduction.md](cases/A_flare_iter_rmp_reproduction.md) |
| C | Divertor-target magnetic footprint (d_max inner/outer, 45 and 60 kAt): FLARE reproduction and mshot footprint vs the published values | Frerichs et al., Nucl. Fusion 64, 076035 (2024); FLARE paper Fig. 8 | FLARE reproduces the four d_max values within 0.1 cm; mshot within 0.5 cm of FLARE (1 cm criterion) — see caveats | [cases/C_footprint.md](cases/C_footprint.md) |
| B | Field-line pointwise comparison with FLARE | | **planned**, no results yet | |

## Summary of results (ITER n=3 RMP, d_max in cm; grid spacing 0.2 cm)

| Target / current | Published | FLARE, our run (psi_min = 1 crossing) | FLARE code's own rule (Lpt > 1) | mshot standard (psi_min = 1 crossing) |
|---|---|---|---|---|
| inner, 45 kAt | 17.6 (*) | 17.61 | 17.40 | 17.58 |
| outer, 45 kAt | 30.6 | 30.62 | 30.60 | 30.60 |
| inner, 60 kAt (**) | 24.9 (*) | 24.88 | 20.60 | 24.42 |
| outer, 60 kAt (**) | 52.7 (*) | 52.71 | 52.60 | 53.01 |

(*) The outer 45 kAt value (30.6 cm) was checked against the text of arXiv:2402.05225 (Fig. 8 caption). The other
published values are quoted from Frerichs et al., Nucl. Fusion 64, 076035 (2024) and were not independently
re-checked against the paper text here.
(**) 60 kAt is **not** a separate MARS-F calculation. Both FLARE and mshot scale the 45 kAt response linearly
(amplitude 60/45). Whether this equals the response used for the published 60 kAt numbers is unknown.

Reading guide:
- The published d_max is defined with psi_min < 1; the FLARE code (`footprint_parameters`) uses Lpt > 1 instead. They agree
  at 45 kAt and outer 60 kAt, and differ by 4.3 cm at inner 60 kAt (24.88 vs 20.60). Both are reported.
- FLARE normalises psi_N at the X-point (not at the g-file's boundary flux, which differs by up to 0.005).
- mshot uses a polygonal first wall; FLARE uses a B-spline wall.
- Tolerance sensitivity (mshot): outer 45 kAt d_max 30.60 cm (mshot standard) and 30.80 cm (mshot fine) — one grid cell.

## Performance (raw timing, not an equal-error comparison)

One core, Intel Xeon Gold 6530 node, 756-node outer-target test grid, whole run including the X-point search (mshot) or
the connection calculation (FLARE), 3 repeats for mshot, one measurement for FLARE:

| Code / setting | Wall time |
|---|---|
| mshot standard | 4.0 s (3.97–4.03) |
| mshot fine | 10.8 s (10.8–11.1) |
| FLARE (default footprint procedure, adaptive step, absolute tolerance 1e-7 m) | 11.6 s |

These runs were **not** matched in d_max error, so no speed-up statement is made. An equal-error timing is open.
Full-grid (601 x 351) runs were done on shared nodes while other jobs were running and are not used for timing.

## Versions and hardware

- FLARE: source snapshot with CHANGELOG release 1.4.5 (2026-07-21), GNU Fortran 14.2 build, MOOSE library as required by FLARE.
- mshot: 1.8 (2026-12-28; adds the footprint feature, results here were produced with the development copy that became 1.8).
- Hardware: single-socket jobs on Intel Xeon Gold 6530 nodes of a Slurm cluster; core counts are given on each case page.

## Limitations

- Case A reproduces FLARE with FLARE. It is not a test of mshot.
- Case C compares footprints; statistics over the whole grid are available only for the outer target at 45 kAt
  (other cases: d_max only).
- The footprint comparison is a statement about d_max and map statistics. It is not a statement about the pointwise
  agreement of field lines (case B, planned).
- Footprint maps near the chaotic boundary depend on the connection-length cap (1000 m) and on the wall
  representation; the disagreement between codes is concentrated there.

## Reproduction, citation, licences

- How to reproduce the FLARE side without mshot: [REPRODUCE.md](REPRODUCE.md).
- Upstream: FLARE (MIT licence, Copyright (c) 2024 Heinke Frerichs), https://gitlab.com/hfrerichs/flare ; documentation
  https://hfrerichs.gitlab.io/flare ; FLARE paper https://arxiv.org/abs/2402.05225 ; FLARE README also cites
  https://doi.org/10.1088/1741-4326/ad7303. The ITER example data in the FLARE repository ask users to cite
  H. Frerichs et al. 2024 Nucl. Fusion 64 076035.
- Figures in `figures/` are our own plots of results that we computed from those public inputs; they contain no
  upstream files.
- How to cite: there is no mshot paper yet; please cite this repository (URL and commit hash) together with the
  upstream references above.
- Licence: all rights reserved for the contents of this repository unless stated otherwise.
- Figure scripts: `scripts/plot_footprint_map.py` (plots a result table).
