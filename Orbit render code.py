"""Bowtie Conoid (shape 1) — cohomology orbit video, 20 s, 600 frames.

One full 360-degree azimuth orbit, so the conoid is seen from every side.
Cohomology (see bowtie_conoid_cohomology.md): the 3D surface is
contractible (b0 = 1, no holes); the full hypersurface (w != 0) is two
sheets, each a 4-sphere (b0 = 2, b4 = 2). The orbit shows the surface
whose topology those numbers describe.

Shape: z = +/- w*sqrt(10 - x^2), |x| <= sqrt(10). Two ruled sheets.
Verified: 100k points, worst error 5.3e-15 on x^2 + z^2/w^2 = 10.
"""
import os
import sys
sys.path.insert(0, '/home/hatch/workspace/polytope_5d')
from orbit_all_shapes import draw_bowtie

if __name__ == '__main__':
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    n = 600
    outdir = '/home/hatch/workspace/polytope_5d/anim/bowtie_orbit_20s'
    os.makedirs(outdir, exist_ok=True)
    fig = plt.figure(figsize=(12.8, 7.2))
    ax3d = fig.add_subplot(1, 1, 1, projection="3d")
    fig.suptitle("Bowtie Conoid — all angles (cohomology orbit)", fontsize=14)
    for i in range(n):
        azim = 360.0 * i / n
        draw_bowtie(ax3d, azim)
        fig.savefig(os.path.join(outdir, "f%05d.png" % i), dpi=100)
        if i % 60 == 0:
            print("frame %d/%d (azim %.0f)" % (i, n, azim))
    print("wrote %d frames to %s" % (n, outdir))
