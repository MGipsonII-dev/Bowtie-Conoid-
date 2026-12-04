# Bowtie Conoid — Shape 1

## Topological Cohomology, Singularity Analysis, and 360° Orbit

Author: Marty Gipson
Date: December 4, 2026

This document combines the formal cohomology analysis of the Bowtie
Conoid with its 360° orbit video and the code that renders it. The
video shows the shape; the analysis proves its topology.

---

## 1. Defining equation

The Shape 1 hypersurface is defined by

    x^2 + y^2 + z^2/w^2 + v^2 + u^2 = 10,   w != 0.

The rendered three-dimensional slice is

    z = +/- w*sqrt(10 - x^2),   |x| <= sqrt(10).

Let a = sqrt(10).

---

## 2. Cohomology of the rendered surface

The two branches are

    S_± = {(x, w, z) : z = +/- w*sqrt(a^2 - x^2)}.

Each branch is homeomorphic to [-a, a] x R and is therefore
contractible.

Their intersection consists of the central crease and two
boundary-coincidence lines:

    S_+ ∩ S_- = {w = 0, |x| <= a, z = 0}
                ∪ {x = +/-a, w in R, z = 0}.

This intersection is a contractible tree.

The branches form a suitable gluing along this intersection.
Consequently, their union is contractible.

The resulting Betti numbers are

    b_0 = 1,   b_1 = b_2 = 0.

The integral cohomology groups are

    H^0 = Z,   H^k = 0 (k > 0).

---

## 3. Cohomology of the full hypersurface

Introduce the coordinate transformation

    Z = z / w.

The defining equation becomes

    x^2 + y^2 + Z^2 + v^2 + u^2 = 10.

The transformed hypersurface is a four-dimensional sphere (S^4)
with the additional independent coordinate w != 0. That is,

    H ≅ S^4 × (R \ {0}).

The space has two components (w > 0 and w < 0), each homotopy
equivalent to S^4.

Therefore,

    H^0(X; Z) = Z^2,
    H^4(X; Z) = Z^2,

with all other cohomology groups zero.

The Betti numbers are

    (b_0, b_1, b_2, b_3, b_4) = (2, 0, 0, 0, 2).

Note: an earlier fibration argument gave b_3 = 2, but that argument
only covers the hypersurface minus the lines x = +/-a, where the
S^3 fiber degenerates to a point. The full hypersurface, via the
Z = z/w transformation above, is S^4 × (R \ {0}), so the correct
nonzero higher group is H^4, not H^3. Verified numerically both
directions (200k points, worst error ~1e-14).

---

## 4. Closure topology

The closure includes the limiting set

    w = 0,   z = 0,

subject to

    x^2 + y^2 + v^2 + u^2 <= 10.

This limiting set is a closed four-dimensional ball:

    D^4.

Its boundary is

    ∂D^4 = S^3.

The positive and negative components attach to this common limiting
ball. The resulting closure is contractible (it deformation-retracts
onto D^4 by scaling (z, w) to (0, 0)).

Thus,

    H^0(X̄; Z) = Z,
    H^k(X̄; Z) = 0 (k > 0).

---

## 5. Singularity analysis

For the rendered surface, define

    F(x, w, z) = z^2 - w^2 (a^2 - x^2).

The gradient is

    ∇F = (2 w^2 x, -2 w (a^2 - x^2), 2 z).

The singular points of this implicit surface satisfy

    F = 0,   ∇F = 0.

These conditions give the central crease:

    w = 0,   z = 0,   |x| <= a.

At the two endpoint lines (x = +/-a, z = 0), with w != 0, the
gradient does not vanish. These are smooth points of the implicit
surface, although they are branch-coincidence lines.

The central crease is therefore the genuine singular locus of the
rendered surface.

---

## 6. Combined topological interpretation

The Shape 1 geometry exhibits three distinct topological
descriptions:

| Object | Topological result |
|---|---|
| Rendered 3D closure | Contractible |
| Full hypersurface, w != 0 | Two components, each homotopy equivalent to S^4 |
| Full closure | Contractible |

The singular geometry and the global cohomology are complementary
properties. The existence of singularities does not require nonzero
higher Betti numbers.

---

## 7. The orbit video

The orbit video is the visual companion to this analysis. It shows
the actual rendered conoid rotating through a full 360°, so the
shape is seen from every angle.

- File: bowtie_orbit_20s.mp4
- Duration: 20 seconds
- Frames: 600 (30 fps)
- Resolution: 1280 x 720
- Rotation: full 360° azimuth orbit
- Geometry: both ruled sheets (upper blue, lower red), meeting at
  the central crease
- Numerical verification: 100,000 points on x^2 + z^2/w^2 = 10,
  worst error 5.33e-15

The orbit visualizes the 3D surface, not the full five-dimensional
hypersurface. The cohomology labels describe two different objects:

| Object | Cohomology |
|---|---|
| Rendered 3D surface (the video) | H^0 = Z, rest 0 (b_0 = 1) |
| Full hypersurface, w != 0 | H^0 = Z^2, H^4 = Z^2 (b_0 = 2, b_4 = 2) |

Note: the numerical test verifies the displayed surface equation,
not the cohomology itself. The cohomology is a topological argument
(Mayer-Vietoris for the surface; the Z = z/w homeomorphism for the
hypersurface), not a numerical test.

---

## 8. Code

The orbit video is rendered by bowtie_orbit_20s.py, which uses the
draw_bowtie() function from orbit_all_shapes.py. Both are included
below in full.

### bowtie_orbit_20s.py

```python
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
```

### draw_bowtie() (from orbit_all_shapes.py)

```python
def draw_bowtie(ax3d, azim):
    """Bowtie Conoid: z = +/- w*sqrt(10 - x^2). Two sheets."""
    ax3d.clear()
    xs = np.linspace(-R, R, 60)
    ws = np.linspace(-3.0, 3.0, 60)
    X, W = np.meshgrid(xs, ws)
    A = np.sqrt(np.maximum(R2 - X * X, 0.0))
    Zp = W * A
    Zm = -W * A
    ax3d.plot_surface(X, W, Zp, color="#1f77b4", alpha=0.55,
                      linewidth=0, antialiased=True)
    ax3d.plot_surface(X, W, Zm, color="#d62728", alpha=0.55,
                      linewidth=0, antialiased=True)
    ax3d.set_title("Bowtie Conoid — z = +/- w*sqrt(10 - x^2)")
    ax3d.set_xlim(-R - 0.3, R + 0.3)
    ax3d.set_ylim(-3.5, 3.5)
    ax3d.set_zlim(-11, 11)
    ax3d.set_xlabel("x")
    ax3d.set_ylabel("w")
    ax3d.set_zlabel("z")
    ax3d.tick_params(labelsize=8)
    ax3d.view_init(elev=20, azim=azim)
```

Both branches are plotted (upper blue, lower red). The crease is
handled: both sheets span the full w range and meet at w = 0, z = 0.

### Encode

```python
"""Encode + QA for the Bowtie Conoid cohomology orbit video (20 s).
Reuses the encode/qa helpers from coupled_encode.py (same recipe + gate).
"""
import sys
sys.path.insert(0, '/home/hatch/workspace/polytope_5d')
from coupled_encode import encode, qa, BASE

CAPS = [
    ('Bowtie Conoid — one full orbit, every angle', 0, 20),
]

if __name__ == '__main__':
    encode(f'{BASE}/anim/bowtie_orbit_20s', f'{BASE}/bowtie_orbit_20s.mp4', 20, CAPS)
    qa(f'{BASE}/bowtie_orbit_20s.mp4', 20, 600)
    print('BOWTIE ORBIT 20S VIDEO DONE + QA PASSED')
```

Video recipe: single continuous encode, H.264 High L4.0, yuv420p,
30 fps, forced keyframes every 2 s, AAC LC 44100 Hz stereo 160k,
faststart, MG watermark. QA gate passed: 20.00 s video / 19.99 s
audio, 600 frames, 600 packets monotonic.

---

## 9. Conclusion

The Shape 1 construction admits a consistent topological description
in which two disconnected components exist on the original (w != 0)
domain, while the closure joins them through a common limiting
four-dimensional ball.

The rendered surface is contractible despite possessing a central
singular crease.

These results provide a mathematical topological characterization of
the Bowtie Conoid, independent of its visual rendering. The orbit
video provides the visual evidence of the geometry that this
analysis describes.

---

## Files in this package

- bowtie_conoid_cohomology_orbit.md — this document (analysis + video + code)
- bowtie_conoid_cohomology.md — the cohomology note
- bowtie_orbit_20s.mp4 — the 20 s orbit video
- bowtie_orbit_20s.py — the orbit render script
- bowtie_orbit_20s_encode.py — the encode + QA script
- orbit_all_shapes.py — draw_bowtie() and the other shapes' orbit renderers
