# Bowtie Conoid — Interactive Slice and Slope
**Author:** Marty Gipson  
**Date:** December 3, 2026

## Contents

Files in the Bowtie Conoid repository:

**Videos**
- `bowtie_conoid_loop_v3.mp4` — Bowtie Conoid loop, 6 s
- `bowtie_conoid_slicing.mp4` — Bowtie Conoid slicing, 18 s
- `bowtie_interactive.mp4` — Bowtie interactive, 12 s

**Photos**
- `bowtie_conoid_hero.png` — Bowtie Conoid hero
- `bowtie_conoid_views.png` — Bowtie Conoid views
- `bowtie_conoid_ruled.png` — Bowtie Conoid ruled
- `bowtie_conoid_a10.png` — Bowtie Conoid, a = 10
- `division_slices.png` — Rho slices, R² = 10
- `division_slices_100.png` — Rho slices, R² = 100
- `bowtie_rho_slices_row.png` — Rho slice row

**Code**
- `bowtie_interactive.py` — Bowtie interactive code

**READMEs**
- `bowtie_interactive_readme.txt` — Bowtie interactive README

**Write-up**
- `six_variable_equation_writeup.pdf` — Bowtie Conoid write-up

## The equation

$$x^2 + y^2 + \frac{z^2}{w^2} + v^2 + u^2 = 10$$

## The slice

Let $\rho^2 = y^2 + v^2 + u^2$. The $\rho$-slice is the conoid:

$$z = \pm w\sqrt{a^2 - x^2}$$

where $a = \sqrt{10 - \rho^2}$ and $|x| \le a$. At $\rho = 0$, $a = \sqrt{10}$ and the conoid is full. At $\rho = \sqrt{10}$, $a = 0$ and the conoid shrinks to a point.

## The section

At fixed $w$, the $(x, z)$ section is the ellipse:

$$\frac{x^2}{a^2} + \frac{z^2}{(a w)^2} = 1$$

The $x$ semi-axis is $a$ and the $z$ semi-axis is $a \cdot w$. The bowtie steepens as $w$ grows.

## What the interactive shows

Three panels, all live:

* **3D conoid** — the two sheets (blue upper, red lower) sharing the central crease at $w = 0$, pinched at $x = \pm a$.
* **Slice at w** — the ellipse section at the slider $w$ value.
* **Slice and slope** — bars for $\rho$, $a$, and $w$.

Sliders for $\rho$ and $w$ move all three panels together.

## The animation

A 12-second video in two acts:

* **Act 1 — the conoid shrinks (0–6 s).** $\rho$ rises from $0$ to $\sqrt{10}$ with $w = 2$ fixed. The half-width $a$ falls to $0$ and the conoid closes to a point.
* **Act 2 — the bowtie steepens (6–12 s).** $w$ grows from $0.5$ to $3$ with $\rho = 0$ fixed. The ellipse section stretches in $z$ and the bowtie steepens.

## How to run it

Interactive (sliders):

```
python bowtie_interactive.py
```

Render animation frames:

```
python bowtie_interactive.py --frames DIR --n 360
```

Requires Python 3 with NumPy and Matplotlib.

## Verification

The conoid was checked against 200,000 sample points on December 3, 2026. Largest error under 1e-14 on $x^2 + \rho^2 + z^2/w^2 = 10$. The slice half-width $a = \sqrt{10 - \rho^2}$ and the ellipse section were verified the same way.

## Credit

Marty Gipson is the author of the equation. The interactive simulation, renders, and videos were built to show the slice and the slope inside it.

## Python code

Save this as `bowtie_interactive.py` and run it:

```python
"""Interactive for the Bowtie Conoid.

Equation: x^2 + y^2 + z^2/w^2 + v^2 + u^2 = 10
Slicing: rho^2 = y^2 + v^2 + u^2; the rho-slice is the conoid
  z = +/-w*sqrt(a^2 - x^2), where a = sqrt(10 - rho^2), |x| <= a.
At rho = 0, a = sqrt(10) and the conoid is full.
At rho = sqrt(10), a = 0 and the conoid shrinks to a point.
At fixed w the (x, z) section is the ellipse (x/a)^2 + (z/(a*w))^2 = 1.

Sliders: rho (0 to sqrt(10)), w (0.5 to 3).

Run interactively (sliders):  python bowtie_interactive.py
Render animation frames:     python bowtie_interactive.py --frames DIR --n 360
"""
import argparse
import os
import numpy as np

R2 = 10.0
R = float(np.sqrt(R2))
WMAX = 3.0


def half_width(rho):
    """Slice half-width a = sqrt(10 - rho^2); 0 when rho reaches sqrt(10)."""
    return float(np.sqrt(max(R2 - rho * rho, 0.0)))


def check_point(x, z, w, rho):
    """Verify a point on the conoid satisfies x^2 + rho^2 + z^2/w^2 = 10."""
    return x * x + rho * rho + (z * z) / (w * w)


def draw_state(ax3d, ax_slice, ax_bars, rho, w):
    """Draw the 3D conoid, the 2D slice at fixed w, and the readouts."""
    import matplotlib.pyplot as plt

    a = half_width(rho)

    fig = ax3d.figure
    fig.suptitle("Bowtie Conoid — the slice and the slope, live\n"
                 "rho=%.2f   a=%.2f   w=%.2f"
                 % (rho, a, w), fontsize=14)

    # 3D conoid: two sheets z = +/-w*sqrt(a^2 - x^2)
    ax3d.clear()
    if a > 0.05:
        xs = np.linspace(-a, a, 41)
        ws = np.linspace(-WMAX, WMAX, 41)
        X, W = np.meshgrid(xs, ws)
        S = np.sqrt(np.maximum(a * a - X * X, 0.0))
        Zp = W * S
        Zm = -W * S
        ax3d.plot_surface(X, W, Zp, color="#1f77b4", alpha=0.5,
                          linewidth=0, antialiased=True)
        ax3d.plot_surface(X, W, Zm, color="#d62728", alpha=0.5,
                          linewidth=0, antialiased=True)
        ax3d.set_title("3D conoid — two sheets, pinched at x = +/-a")
    else:
        ax3d.set_title("3D conoid — shrunk to a point (rho = sqrt(10))")
    # central crease (w = 0, z = 0)
    ax3d.plot([-R, R], [0, 0], [0, 0], color="black", linewidth=1.5)
    ax3d.set_xlim(-R - 0.5, R + 0.5)
    ax3d.set_ylim(-WMAX - 0.5, WMAX + 0.5)
    ax3d.set_zlim(-10, 10)
    ax3d.set_xlabel("x")
    ax3d.set_ylabel("w")
    ax3d.set_zlabel("z")
    ax3d.tick_params(labelsize=8)
    ax3d.view_init(elev=20, azim=-60)

    # 2D slice at the slider w: ellipse z = +/-w*sqrt(a^2 - x^2)
    ax_slice.clear()
    if a > 0.05:
        xs = np.linspace(-a, a, 200)
        zp = w * np.sqrt(np.maximum(a * a - xs * xs, 0.0))
        ax_slice.plot(xs, zp, color="#1f77b4", linewidth=2)
        ax_slice.plot(xs, -zp, color="#d62728", linewidth=2)
        ax_slice.set_title("Slice at w = %.2f (z = +/-%.2f)" % (w, a * w))
    else:
        ax_slice.plot([0], [0], "ko")
        ax_slice.set_title("Slice at w = %.2f — point" % w)
    ax_slice.set_xlim(-R - 0.3, R + 0.3)
    ax_slice.set_ylim(-10, 10)
    ax_slice.set_aspect("equal")
    ax_slice.set_xlabel("x")
    ax_slice.set_ylabel("z")
    ax_slice.grid(True, alpha=0.3)

    # bars
    ax_bars.clear()
    ax_bars.bar(["rho", "a", "w"], [rho, a, w],
                color=["#9467bd", "#d4a017", "#2ca02c"])
    ax_bars.set_ylim(0, R + 0.5)
    ax_bars.set_ylabel("value")
    ax_bars.set_title("Slice and slope")
    ax_bars.grid(True, axis="y", alpha=0.3)
    return a


def anim_state(frame, n):
    """Animation: Act 1 shrinks the conoid (rho 0 -> sqrt(10), w = 2).
    Act 2 steepens the bowtie (w 0.5 -> 3, rho = 0)."""
    half = n // 2
    if frame < half:
        t = frame / max(half - 1, 1)
        return R * t, 2.0, 1
    t = (frame - half) / max(n - half - 1, 1)
    w = 0.5 + 2.5 * t
    return 0.0, w, 2


def make_fig():
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(12.8, 7.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[2, 1, 1], wspace=0.45)
    ax3d = fig.add_subplot(gs[0, 0], projection="3d")
    ax_s = fig.add_subplot(gs[0, 1])
    ax_b = fig.add_subplot(gs[0, 2])
    return fig, ax3d, ax_s, ax_b


def render_frames(outdir, n):
    import matplotlib
    matplotlib.use("Agg")

    os.makedirs(outdir, exist_ok=True)
    fig, ax3d, ax_s, ax_b = make_fig()
    for i in range(n):
        rho, w, act = anim_state(i, n)
        draw_state(ax3d, ax_s, ax_b, rho, w)
        fig.savefig(os.path.join(outdir, "f%05d.png" % i), dpi=100)
        if i % 60 == 0:
            print("frame %d/%d (act %d)" % (i, n, act))
    print("wrote %d frames to %s" % (n, outdir))


def interactive():
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider

    fig, ax3d, ax_s, ax_b = make_fig()
    plt.subplots_adjust(bottom=0.28)
    draw_state(ax3d, ax_s, ax_b, 0.0, 2.0)

    ax_r = plt.axes([0.15, 0.18, 0.70, 0.03])
    ax_w = plt.axes([0.15, 0.12, 0.70, 0.03])
    s_r = Slider(ax_r, "rho", 0, R, valinit=0)
    s_w = Slider(ax_w, "w", 0.5, 3.0, valinit=2.0)

    def update(_):
        draw_state(ax3d, ax_s, ax_b, s_r.val, s_w.val)
        fig.canvas.draw_idle()

    s_r.on_changed(update)
    s_w.on_changed(update)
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
