# Reproducing the FLARE side without mshot

Everything below uses only FLARE and its public example data. Nothing from FLARE is stored in this repository.

## 1. Get FLARE and its data
```sh
git clone https://gitlab.com/hfrerichs/flare      # MIT licence, Copyright (c) 2024 Heinke Frerichs
```
FLARE needs the MOOSE library (https://gitlab.com/hfrerichs/moose) and mpi4py; follow the installation section of the FLARE
README (`cmake --workflow --preset release`). We used GNU Fortran 14.2 and the source at CHANGELOG release 1.4.5.
The ITER data are in `examples/database/ITER/15MA_5.3T/` of the FLARE repository (their README asks to cite
H. Frerichs et al. 2024 Nucl. Fusion 64 076035).

## 2. Case A: repository benchmark
`tests/benchmark/` holds the reference files; `tests/*.f90` define the tests (`ctest` after building). We repeated the
tests through the Python interface and compared the files point by point (differences in the table of
[cases/A_flare_iter_rmp_reproduction.md](cases/A_flare_iter_rmp_reproduction.md)). The arc-length column of `fieldline.dat`
is the only known difference; see the FLARE CHANGELOG entry for release 1.4.3.

## 3. Case C: footprint with FLARE
The official example is `examples/python/radial_incursion.py`. Its core:
```python
model.load("ITER/15MA_5.3T/marsf/n3/xiXmax/Pr03_tfte1/45kAt", database="examples")
tasks.equi2d_footprint_grid("cw", 0.0, 3, 601, 351, 0.0, 70.0, output="ot.grid")   # outer target
tasks.fieldline_connection("ot.grid", output="ot.dat")                             # defaults: 1000 m cap, adaptive 5th-order step
```
```sh
flare footprint_parameters ot.dat      # d_max ("smax") by the Lpt > 1 rule
```
- Inner target: use strike point "ccw" instead of "cw" (we passed the lower X-point, `xpoint=1`, explicitly).
- 60 kAt: set the amplitude factor of the MARS-F response to 60 instead of 45 (we used the amplitude argument of the low-level loader;
  this scales the 45 kAt response linearly).
- psi_min < 1 rule (the published definition): read `minPsiN` from `ot.dat`, reshape to (nv, nu), and for each toroidal column
  find the largest v at which `minPsiN` crosses 1 going away from the strike point (linear interpolation); d_max is the maximum over columns.
- Grid: 601 x 351 nodes, v = 0–70 cm (0.2 cm spacing), phi = -60..60 degrees.
- The full grid is slow (about 15 ms per node on one core): we split the toroidal index over 16 single-core processes.

## 4. Expected numbers
See the tables in [README.md](README.md). FLARE normalises psi_N at the X-point (lower X-point psi_N = 1), not at the g-file boundary flux.

## 5. Plotting
`scripts/plot_footprint_map.py` plots a table with columns `id iu iv v phi R Z Lc ... Lpt minPsiN`.
