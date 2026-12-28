# Gallery: mshot examples

All figures were computed with mshot 1.8 from public inputs and are meant as illustrations of what the tool does.
They are not validated physics predictions (collisionless guiding-centre orbits, no radial electric field).

| Figure | What it shows | Input |
|---|---|---|
| `gallery/fig1_flt_poincare_rmp.png` | Field-line tracing (FLT): Poincaré section and (theta, psi_N) view of ITER 15 MA / 5.3 T with an n = 3 MARS-F perturbation (45 kAt): island chains and a stochastic edge; 639 lines, 600 turns each | FLARE ITER example (equilibrium and MARS-F response) |
| `gallery/fig2_footprint_maps.png` | Divertor-target footprint maps (minimum psi_N and connection length) for the outer and inner target, same case | FLARE ITER example |
| `gallery/fig3_gc_iter_alpha_orbits.png` | Guiding-centre (GC) orbits of 3.5 MeV alphas in the axisymmetric ITER equilibrium: co/counter-passing, banana, wide banana and two edge particles lost at the LCFS | FLARE ITER example (g-file) |
| `gallery/fig4_gc_qa_stellarator.png` | GC alphas in the Landreman-Paul quasi-axisymmetric stellarator (reactor-scaled): 3-D orbits, a poloidal section and the loss fraction versus time for 512 markers started at s0 = 0.7 | Zenodo 10.5281/zenodo.5645413 (Landreman and Paul, PRL 128, 035001 (2022)) |
| `gallery/fig5_overview_2x2.png` | Overview of the four panels above | as above |

Notes
- Fig. 3: the ITER equilibrium is axisymmetric (no n = 3 field in the GC run); the twelve-marker selection is illustrative.
  Lost markers stop at psi_N = 1, not at the first wall.
- Fig. 4: the 15 % loss refers to this particular marker set (s0 = 0.7, uniform pitch, 0.05 s) and is not a loss
  prediction; the equilibrium resolution was not studied.
- Figs. 1-2: psi_N is normalised with the g-file boundary flux, which differs from FLARE's X-point normalisation by up to 0.005.
- Inputs are not redistributed; see [REPRODUCE.md](REPRODUCE.md) for the upstream sources.
