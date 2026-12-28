"""Plot a footprint map (min psi_N and connection length) from a result table with the columns
id iu iv v phi R Z Lc ... Lpt minPsiN (whitespace separated, '#' comment lines).
usage: plot_footprint_map.py table.dat out.png "title" dmax_psi_cm dmax_lpt_cm"""
import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
f, out, title, dpsi, dlpt = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
a = np.loadtxt(f)
iu = a[:, 1].astype(int) - 1; iv = a[:, 2].astype(int) - 1
nu, nv = iu.max() + 1, iv.max() + 1
def g(c):
    m = np.full((nv, nu), np.nan); m[iv, iu] = a[:, c]; return m
v, ph, lc, lp, mp = g(3), g(4), g(7), g(10), g(11)
fig, axs = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
ax = axs[0]
pc = ax.pcolormesh(ph, v, mp, shading='auto', cmap='viridis_r', vmin=min(0.9, np.nanmin(mp)), vmax=1.05)
fig.colorbar(pc, ax=ax, label=r'min $\psi_N$ along the line')
ax.contour(ph, v, mp, levels=[1.0], colors='w', linewidths=0.8)
ax.axhline(dpsi, color='r', ls='--', lw=1.2, label=r'$d_{max}$ ($\psi_{min}<1$) = %.2f cm' % dpsi)
ax.axhline(dlpt, color='r', ls=':', lw=1.2, label=r'$d_{max}$ (Lpt > 1) = %.2f cm' % dlpt)
ax.set_xlabel('toroidal angle [deg]'); ax.set_ylabel('distance along target from strike point [cm]')
ax.set_title('(a) minimum $\\psi_N$', fontsize=10); ax.legend(fontsize=8, loc='upper right')
ax = axs[1]
pc = ax.pcolormesh(ph, v, lc, shading='auto', cmap='magma', norm=LogNorm(vmin=max(1.0, np.nanmin(lc)), vmax=np.nanmax(lc)))
fig.colorbar(pc, ax=ax, label='connection length [m]')
ax.contour(ph, v, lp, levels=[1.0], colors='c', linewidths=0.8)
ax.set_xlabel('toroidal angle [deg]'); ax.set_title('(b) connection length (cyan: 1 poloidal turn)', fontsize=10)
fig.suptitle(title, fontsize=10); fig.tight_layout(); fig.savefig(out, dpi=130)
