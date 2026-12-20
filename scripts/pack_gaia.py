"""Gaia DR3 stars for the PC detail level -> stars_gaia_NN.txt and build_gaia.js.
Source: the Gaia DR3 repack at github.com/ngwnos/gaia-dr3-chunked (44.2 million stars sorted by G, positive parallaxes,
with BP-RP and a distance for each), chunks 0-99: the 10 million brightest, to G = 13.4. Gaia DR3: ESA/Gaia/DPAC,
CC BY-SA 3.0 IGO.
- Stars already in stars_athyg.txt (AT-HYG to V = 11, which also holds the bright stars Gaia lacks) are dropped:
  matched by position (Gaia moved back to epoch J2000 with its proper motion, 5" radius) and |G - V| < 2.
- V and B-V for the rest come from G and BP-RP through polynomials fitted to those matched stars.
- 8 bytes a star, planar: direction as octahedral uint16 x2, distance as uint16 of ln(d/D0)/ln(D1/D0), abs V byte
  ((M+12)*8, as in stars_athyg), B-V byte ((B-V+0.5)*100). Sorted by G; split into files of equal size."""
import sys, json, base64, glob
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
gaia_dir, m11, outdir, nchunks, nparts = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
dt = np.dtype([('ra','<f4'),('dec','<f4'),('plx','<f4'),('pmra','<f4'),('pmdec','<f4'),('rv','<f4'),('g','<f4'),('bprp','<f4'),('teff','<f4'),('dist','<f4'),('l','<f4'),('b','<f4')])
G = np.concatenate([np.fromfile(f'{gaia_dir}/chunk_{i:04d}.bin', dtype=dt) for i in range(nchunks)])
print('gaia stars', len(G), 'G', float(G['g'].min()), float(G['g'].max()))
# positions moved back from epoch J2016.0 to J2000.0 (ICRS ~ the J2000 equatorial frame of the rest of the page)
dec0 = np.radians(G['dec'].astype(np.float64)); cosd = np.maximum(np.cos(dec0), 1e-6)
ra = np.radians(G['ra'].astype(np.float64)) - np.radians(G['pmra'].astype(np.float64) * 16.0 / 3.6e6) / cosd   # pmra includes cos(dec)
de = dec0 - np.radians(G['pmdec'].astype(np.float64) * 16.0 / 3.6e6)
u = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1)
A = pd.read_csv(m11, usecols=['ra', 'dec', 'mag', 'ci'], low_memory=False)
ara, ade = np.radians(A.ra.to_numpy() * 15.0), np.radians(A.dec.to_numpy())
au = np.stack([np.cos(ade) * np.cos(ara), np.cos(ade) * np.sin(ara), np.sin(ade)], 1)
tree = cKDTree(au)
r = 2 * np.sin(np.radians(5 / 3600) / 2)
dd, ii = tree.query(u, k=1, distance_upper_bound=r, workers=2)
hit = np.isfinite(dd)
hit[hit] &= np.abs(G['g'][hit] - A.mag.to_numpy()[ii[hit]]) < 2.0
print('already in AT-HYG (dropped):', int(hit.sum()))
# calibrate V - G and B - V against BP - RP on the matched stars
bp = G['bprp'][hit].astype(np.float64); vg = A.mag.to_numpy()[ii[hit]] - G['g'][hit]; bv = A.ci.to_numpy()[ii[hit]]
ok = np.isfinite(bp) & np.isfinite(vg) & np.isfinite(bv) & (bp > -0.4) & (bp < 3.0) & (A.mag.to_numpy()[ii[hit]] > 6)
def robust_fit(x, y, deg=3):
    m = np.ones_like(x, bool)
    for _ in range(4):
        c = np.polyfit(x[m], y[m], deg); res = y - np.polyval(c, x); s = 1.4826 * np.median(np.abs(res[m])); m = np.abs(res) < 3 * s
    return c, float(s)
cV, sV = robust_fit(bp[ok], vg[ok]); cB, sB = robust_fit(bp[ok], bv[ok], 2)   # B-V: a gentle curve, few very red stars to fit
print('B-V at BP-RP 0, 0.8, 1.5, 2.5:', np.round(np.polyval(cB, [0, 0.8, 1.5, 2.5]), 2), '· V-G:', np.round(np.polyval(cV, [0, 0.8, 1.5, 2.5]), 2))
print('V-G fit', np.round(cV, 4), 'scatter', round(sV, 3), '· B-V fit', np.round(cB, 4), 'scatter', round(sB, 3), '· from', int(ok.sum()), 'stars')
K = ~hit; g = G['g'][K].astype(np.float64); bpk = np.clip(np.nan_to_num(G['bprp'][K].astype(np.float64), nan=0.8), -0.4, 3.0)
V = g + np.polyval(cV, bpk); BV = np.clip(np.polyval(cB, np.minimum(bpk, 2.6)), -0.35, 2.0); d = G['dist'][K].astype(np.float64); uk = u[K]
M = V - 5 * np.log10(d / 10)
absq = np.clip(np.round((M + 12) * 8), 0, 254).astype(np.uint8)
bvq = np.clip(np.round((BV + 0.5) * 100), 0, 255).astype(np.uint8)
# octahedral directions
s = np.abs(uk).sum(1, keepdims=True); o = uk / s
x, y, z = o[:, 0].copy(), o[:, 1].copy(), o[:, 2]
neg = z < 0; xs, ys = x[neg].copy(), y[neg].copy()
x[neg] = (1 - np.abs(ys)) * np.where(xs >= 0, 1, -1); y[neg] = (1 - np.abs(xs)) * np.where(ys >= 0, 1, -1)
ox = np.round((x * 0.5 + 0.5) * 65535).astype(np.uint16); oy = np.round((y * 0.5 + 0.5) * 65535).astype(np.uint16)
D0, D1 = 0.5, 100000.0
lq = np.round(np.clip(np.log(d / D0) / np.log(D1 / D0), 0, 1) * 65535).astype(np.uint16)
n = len(d); bounds = np.linspace(0, n, nparts + 1).astype(int); parts = []; gmax = []
for k in range(nparts):
    a, b = bounds[k], bounds[k + 1]
    blob = ox[a:b].tobytes() + oy[a:b].tobytes() + lq[a:b].tobytes() + absq[a:b].tobytes() + bvq[a:b].tobytes()
    open(f'{outdir}/stars_gaia_{k + 1:02d}.txt', 'w').write(base64.b64encode(blob).decode()); parts.append(int(b - a)); gmax.append(round(float(g[b - 1]), 2))
# a check of the encoding: decode a sample the way the page will
idx = np.random.default_rng(1).integers(0, n, 20000)
X = ox[idx] / 65535 * 2 - 1; Y = oy[idx] / 65535 * 2 - 1; Z = 1 - np.abs(X) - np.abs(Y); t = np.maximum(-Z, 0)
X = X + np.where(X >= 0, -t, t); Y = Y + np.where(Y >= 0, -t, t); w = np.stack([X, Y, Z], 1); w /= np.linalg.norm(w, axis=1, keepdims=True)
ang = np.degrees(np.arccos(np.clip((w * uk[idx]).sum(1), -1, 1))) * 3600
dq = D0 * (D1 / D0) ** (lq[idx] / 65535)
print(f'encoding check: direction error median {np.median(ang):.1f}" max {ang.max():.1f}" · distance error max {np.max(np.abs(dq / d[idx] - 1)) * 100:.3f}%')
open(f'{outdir}/build_gaia.js', 'w').write('// The PC detail level: Gaia DR3 (ESA/Gaia/DPAC, CC BY-SA 3.0 IGO) via github.com/ngwnos/gaia-dr3-chunked, in stars_gaia_NN.txt.\n'
    'const STARS_GAIA=' + json.dumps({'parts': parts, 'gMax': gmax, 'n': int(n), 'D0': D0, 'D1': D1, 'dropped': int(hit.sum())}) + ';\n')
print('kept', n, 'in', nparts, 'files of', parts[0], '· G limits', gmax)
