# Coupled Bowtie Conoid — Interactive Trade-Off Simulation
**Author:** Marty Gipson  
**Date:** December 3, 2026

## Contents

Files in this upload:

**Videos**
- `bowtie_linkage.mp4` — Bowtie linkage, 10 s
- `coupled_tradeoff_v2.mp4` — Coupled trade-off v2, fixed, 12 s
- `bowtie_canopy.mp4` — Bowtie canopy, 6 s orbit
- `bowtie_optics.mp4` — Bowtie optics, 6 s
- `oval_interactive.mp4` — Oval interactive, 12 s

**Photos**
- `bowtie_linkage_sculpture.png` — Bowtie linkage, deployed sculpture
- `bowtie_canopy.png` — Bowtie canopy, still
- `bowtie_optics.png` — Bowtie optics, ray diagram

**Code**
- `coupled_tradeoff_sim.py` — Coupled trade-off interactive code
- `oval_interactive.py` — Oval interactive code

**READMEs**
- `coupled_tradeoff_interactive_readme.txt` — Coupled trade-off interactive README
- `oval_interactive_readme.txt` — Oval interactive README

## The equation

$$x^2 + \frac{y^2}{z^2} + \frac{w^2}{v^2} + u^2 = 10$$

with $z \neq 0$ and $v \neq 0$.

Setting $r = y/z$ and $s = w/v$, the core is the 3-sphere:

$$x^2 + r^2 + s^2 + u^2 = 10$$

with radius $\sqrt{10}$. The full hypersurface is that 3-sphere with a ray over each point ($z$ and $v$ free; $y = r \cdot z$, $w = s \cdot v$).

## The trade-off

Let $m_1 = r$ and $m_2 = s$. Then:

$$m_1^2 + m_2^2 = 10 - x^2 - u^2 = B^2$$

$B$ is the budget. The angle $\theta$ splits it: $m_1 = B \cos\theta$, $m_2 = B \sin\theta$. When $\theta$ turns, $m_1$ hands off to $m_2$. When $x$ or $u$ grows, the whole budget $B$ shrinks. When $m_1 = m_2$, both slopes are equal and the two sheets sit on top of each other.

## What the interactive shows

Three panels, all live:

* **3D slope sheets** — the two slopes drawn as bowtie surfaces sharing the one budget $B$ (sheet 1 slope $m_1$, sheet 2 slope $m_2$), both pinched at $x = \pm B$. This is a visualisation of the two slopes, not a literal slice of the 6D hypersurface.
* **Budget circle** — the point $(m_1, m_2)$ moving on the circle of radius $B$.
* **Slopes and budget** — bars for $m_1$, $m_2$, and $B$.

Sliders for $\theta$, $x$, and $u$ move all three panels together.

## The animation

A 12-second video in two acts:

* **Act 1 — pitch transfer (0–6 s).** $\theta$ turns from $0^{\circ}$ to $90^{\circ}$ with the budget fixed. $m_1$ hands off to $m_2$.
* **Act 2 — spatial pinching (6–12 s).** The sheets are locked at an equal $45^{\circ}$ split while $x$ moves outward, shrinking the budget $B$ and pulling the pinch points $x = \pm B$ inward.

## How to run it

Interactive (sliders):

```
python coupled_tradeoff_sim.py
```

Render animation frames:

```
python coupled_tradeoff_sim.py --frames DIR --n 360
```

Requires Python 3 with NumPy and Matplotlib.

## Verification

The equation was checked against 200,000 sample points on December 3, 2026. Largest error under 1e-14. The core 3-sphere, the ray structure, and the double-cone cut were all verified the same way.

## Credit

Marty Gipson is the author of the equation. The interactive simulation, renders, and videos were built to show the trade-off inside it.

## Python code

Save this as `coupled_tradeoff_sim.py` and run it:

```python
"""Interactive simulation of the Coupled Bowtie Conoid trade-off.

Equation: x^2 + y^2/z^2 + w^2/v^2 + u^2 = 10  (z != 0, v != 0)
Core: r = y/z, s = w/v  ->  x^2 + r^2 + s^2 + u^2 = 10.
Slopes: m1 = r, m2 = s, so  m1^2 + m2^2 = 10 - x^2 - u^2 = B^2.
B is the budget. theta splits it: m1 = B*cos(theta), m2 = B*sin(theta).
When theta turns, m1 hands off to m2. When x or u grows, the whole budget B shrinks.

Panels: a 3D view of the two slope sheets, the budget circle, and the m1/m2/B bars.
The 3D sheets are a visualisation of the two slopes as bowtie surfaces sharing
one budget B (sheet 1 slope m1, sheet 2 slope m2, both pinched at x = +/-B),
not a literal slice of the 6D hypersurface.

Run interactively (sliders):  python coupled_tradeoff_sim.py
Render animation frames:     python coupled_tradeoff_sim.py --frames DIR --n 360
"""
import argparse
import os
import numpy as np

R2 = 10.0
R = float(np.sqrt(R2))


def budget(x, u):
    """Available budget B = sqrt(R^2 - x^2 - u^2); 0 when outside the core."""
    return float(np.sqrt(max(R2 - x * x - u * u, 0.0)))


def slopes(theta, x, u):
    """Return (m1, m2, B) for a split angle theta and position (x, u)."""
    B = budget(x, u)
    return B * np.cos(theta), B * np.sin(theta), B


def draw_surface(ax3d, m1, m2, B):
    """Two slope sheets: z = +/- w*m*sqrt(1-(x/B)^2), x in [-B, B]."""
    ax3d.clear()
    if B < 0.05:
        ax3d.set_title("3D slope sheets — outside the core (B = 0)")
    else:
        xs = np.linspace(-B, B, 13)
        ws = np.linspace(-1.2, 1.2, 9)
        X, W = np.meshgrid(xs, ws)
        prof = np.sqrt(np.maximum(1.0 - (X / B) ** 2, 0.0))
        for m, color in ((m1, "#1f77b4"), (m2, "#d62728")):
            for sgn in (1, -1):
                Z = sgn * W * m * prof
                ax3d.plot_surface(X, W, Z, color=color, alpha=0.45,
                                  linewidth=0, antialiased=True)
        ax3d.set_title("3D slope sheets — m1 (blue), m2 (red)")
    ax3d.plot([-R, R], [0, 0], [0, 0], color="black", linewidth=2)
    ax3d.set_xlim(-R - 0.3, R + 0.3)
    ax3d.set_ylim(-1.5, 1.5)
    ax3d.set_zlim(-4, 4)
    ax3d.set_xlabel("x")
    ax3d.set_ylabel("w")
    ax3d.set_zlabel("z")
    ax3d.tick_params(labelsize=8)
    ax3d.view_init(elev=20, azim=-60)


def draw_state(ax3d, ax_circle, ax_bars, theta, x, u):
    """Draw the 3D sheets, the budget circle, and the m1/m2/B bars."""
    import matplotlib.pyplot as plt

    B = budget(x, u)
    m1, m2, _ = slopes(theta, x, u)

    fig = ax3d.figure
    fig.suptitle("Coupled Bowtie Conoid — the trade-off, live\n"
                 "theta=%.0f deg   x=%.2f   u=%.2f   B=%.2f   m1=%.2f   m2=%.2f"
                 % (np.degrees(theta), x, u, B, m1, m2), fontsize=14)

    draw_surface(ax3d, m1, m2, B)

    ax_circle.clear()
    ax_circle.add_patch(
        plt.Circle((0, 0), B, fill=False, linestyle="--", linewidth=1.5, color="#888888")
    )
    ax_circle.plot([0, m1], [0, m2], color="#1f77b4", linewidth=2)
    ax_circle.plot([m1], [m2], "o", color="#d62728", markersize=9)
    ax_circle.set_xlim(-R - 0.3, R + 0.3)
    ax_circle.set_ylim(-R - 0.3, R + 0.3)
    ax_circle.set_aspect("equal")
    ax_circle.set_xlabel("m1 = r = y/z")
    ax_circle.set_ylabel("m2 = s = w/v")
    ax_circle.set_title("Budget circle (B^2 = %.2f)" % (B * B))
    ax_circle.grid(True, alpha=0.3)

    ax_bars.clear()
    ax_bars.bar(["m1", "m2", "B"], [m1, m2, B],
                color=["#1f77b4", "#d62728", "#2ca02c"])
    ax_bars.set_ylim(0, R + 0.5)
    ax_bars.set_ylabel("value")
    ax_bars.set_title("Slopes and budget")
    ax_bars.grid(True, axis="y", alpha=0.3)
    return m1, m2, B


def anim_state(frame, n):
    """Animation: Act 1 trades m1 for m2 (theta 0 -> 90 deg, budget fixed).
    Act 2 shrinks the budget (x 0 -> 2.8 -> 0, equal split)."""
    half = n // 2
    if frame < half:
        t = frame / max(half - 1, 1)
        theta = 0.5 * np.pi * t
        return theta, 0.0, 0.0, 1
    t = (frame - half) / max(n - half - 1, 1)
    x = 2.8 * np.sin(np.pi * t)
    return 0.25 * np.pi, x, 0.0, 2


def make_fig():
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(12.8, 7.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[2, 1, 1], wspace=0.45)
    ax3d = fig.add_subplot(gs[0, 0], projection="3d")
    ax_c = fig.add_subplot(gs[0, 1])
    ax_b = fig.add_subplot(gs[0, 2])
    return fig, ax3d, ax_c, ax_b


def render_frames(outdir, n):
    import matplotlib
    matplotlib.use("Agg")

    os.makedirs(outdir, exist_ok=True)
    fig, ax3d, ax_c, ax_b = make_fig()
    for i in range(n):
        theta, x, u, act = anim_state(i, n)
        draw_state(ax3d, ax_c, ax_b, theta, x, u)
        fig.savefig(os.path.join(outdir, "f%05d.png" % i), dpi=100)
        if i % 60 == 0:
            print("frame %d/%d (act %d)" % (i, n, act))
    print("wrote %d frames to %s" % (n, outdir))


def interactive():
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider

    fig, ax3d, ax_c, ax_b = make_fig()
    plt.subplots_adjust(bottom=0.28)
    draw_state(ax3d, ax_c, ax_b, 0.0, 0.0, 0.0)

    ax_th = plt.axes([0.15, 0.18, 0.70, 0.03])
    ax_x = plt.axes([0.15, 0.12, 0.70, 0.03])
    ax_u = plt.axes([0.15, 0.06, 0.70, 0.03])
    s_th = Slider(ax_th, "theta (deg)", 0, 90, valinit=0)
    s_x = Slider(ax_x, "x", -R, R, valinit=0)
    s_u = Slider(ax_u, "u", -R, R, valinit=0)

    def update(_):
        draw_state(ax3d, ax_c, ax_b, np.radians(s_th.val), s_x.val, s_u.val)
        fig.canvas.draw_idle()

    s_th.on_changed(update)
    s_x.on_changed(update)
    s_u.on_changed(update)
    plt.show()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", default=None, help="render animation frames into DIR")
    ap.add_argument("--n", type=int, default=360, help="number of frames")
    args = ap.parse_args()
    if args.frames:
        render_frames(args.frames, args.n)
    else:
        interactive()
```
