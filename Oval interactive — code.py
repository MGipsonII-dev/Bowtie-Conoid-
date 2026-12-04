"""Interactive for the Oval Bowtie Conoid.

Equation: t^2 + x^2/y^2 + z^2 + w^2 + v^2/u^2 + s^2 = 10  (y != 0, u != 0)
Fixed-y section: ellipsoid x^2/y^2 + z^2 + w^2 = 10.
  x semi-axis = y*sqrt(10), z and w semi-axes = sqrt(10).
  The ellipsoid is prolate along x, stretched by y (2:1 at y=2, 3:1 at y=3).
Pinch rim: sigma^2 = t^2 + s^2; rim radius = sqrt(10 - sigma^2), a circle
  in the z-w plane at x = 0. At sigma = sqrt(10) the rim closes to a point
  and the slice is the y-axis line.

Sliders: sigma (0 to sqrt(10)), y (0.5 to 3).

Run interactively (sliders):  python oval_interactive.py
Render animation frames:     python oval_interactive.py --frames DIR --n 360
"""
import argparse
import os
import numpy as np

R2 = 10.0
R = float(np.sqrt(R2))


def rim_radius(sigma):
    """Pinch rim radius = sqrt(10 - sigma^2); 0 when sigma reaches sqrt(10)."""
    return float(np.sqrt(max(R2 - sigma * sigma, 0.0)))


def ellipsoid_axes(y):
    """Semi-axes of the fixed-y ellipsoid: (x, z, w)."""
    return abs(y) * R, R, R


def draw_state(ax3d, ax_rim, ax_bars, sigma, y):
    """Draw the 3D ellipsoid + ring, the 2D rim circle, and the readouts."""
    import matplotlib.pyplot as plt

    rim = rim_radius(sigma)
    ax_x, ax_z, ax_w = ellipsoid_axes(y)

    fig = ax3d.figure
    fig.suptitle("Oval Bowtie Conoid — the pinch and the stretch, live\n"
                 "sigma=%.2f   rim=%.2f   y=%.2f   x-extent=%.2f"
                 % (sigma, rim, y, ax_x), fontsize=14)

    # 3D ellipsoid + pinch ring
    ax3d.clear()
    phi = np.linspace(0, np.pi, 13)
    th = np.linspace(0, 2 * np.pi, 25)
    P, T = np.meshgrid(phi, th)
    X = ax_x * np.cos(P)
    Z = ax_z * np.sin(P) * np.cos(T)
    W = ax_w * np.sin(P) * np.sin(T)
    ax3d.plot_surface(X, W, Z, color="#1f77b4", alpha=0.45,
                      linewidth=0, antialiased=True)
    if rim > 0.05:
        t = np.linspace(0, 2 * np.pi, 100)
        ax3d.plot(np.zeros_like(t), rim * np.cos(t), rim * np.sin(t),
                  color="#d4a017", linewidth=3)
        ax3d.set_title("3D ellipsoid + gold pinch ring")
    else:
        ax3d.set_title("3D ellipsoid — rim closed (sigma = sqrt(10))")
    ax3d.plot([0, 0], [0, 0], [-R - 0.5, R + 0.5], color="black", linewidth=1)
    ax3d.set_xlim(-10, 10)
    ax3d.set_ylim(-R - 0.5, R + 0.5)
    ax3d.set_zlim(-R - 0.5, R + 0.5)
    ax3d.set_xlabel("x")
    ax3d.set_ylabel("w")
    ax3d.set_zlabel("z")
    ax3d.tick_params(labelsize=8)
    ax3d.view_init(elev=20, azim=-60)

    # 2D rim circle
    ax_rim.clear()
    ax_rim.add_patch(plt.Circle((0, 0), rim, fill=False, color="#d4a017",
                                linewidth=2.5))
    ax_rim.set_xlim(-R - 0.3, R + 0.3)
    ax_rim.set_ylim(-R - 0.3, R + 0.3)
    ax_rim.set_aspect("equal")
    ax_rim.set_xlabel("z")
    ax_rim.set_ylabel("w")
    ax_rim.set_title("Pinch rim (radius = %.2f)" % rim)
    ax_rim.grid(True, alpha=0.3)

    # bars
    ax_bars.clear()
    ax_bars.bar(["sigma", "rim", "y"], [sigma, rim, y],
                color=["#9467bd", "#d4a017", "#2ca02c"])
    ax_bars.set_ylim(0, R + 0.5)
    ax_bars.set_ylabel("value")
    ax_bars.set_title("Pinch and stretch")
    ax_bars.grid(True, axis="y", alpha=0.3)
    return rim, ax_x


def anim_state(frame, n):
    """Animation: Act 1 closes the rim (sigma 0 -> sqrt(10), y = 2).
    Act 2 stretches the oval (y 0.5 -> 3, sigma = 0)."""
    half = n // 2
    if frame < half:
        t = frame / max(half - 1, 1)
        return R * t, 2.0, 1
    t = (frame - half) / max(n - half - 1, 1)
    y = 0.5 + 2.5 * t
    return 0.0, y, 2


def make_fig():
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(12.8, 7.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[2, 1, 1], wspace=0.45)
    ax3d = fig.add_subplot(gs[0, 0], projection="3d")
    ax_r = fig.add_subplot(gs[0, 1])
    ax_b = fig.add_subplot(gs[0, 2])
    return fig, ax3d, ax_r, ax_b


def render_frames(outdir, n):
    import matplotlib
    matplotlib.use("Agg")

    os.makedirs(outdir, exist_ok=True)
    fig, ax3d, ax_r, ax_b = make_fig()
    for i in range(n):
        sigma, y, act = anim_state(i, n)
        draw_state(ax3d, ax_r, ax_b, sigma, y)
        fig.savefig(os.path.join(outdir, "f%05d.png" % i), dpi=100)
        if i % 60 == 0:
            print("frame %d/%d (act %d)" % (i, n, act))
    print("wrote %d frames to %s" % (n, outdir))


def interactive():
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider

    fig, ax3d, ax_r, ax_b = make_fig()
    plt.subplots_adjust(bottom=0.28)
    draw_state(ax3d, ax_r, ax_b, 0.0, 2.0)

    ax_s = plt.axes([0.15, 0.18, 0.70, 0.03])
    ax_y = plt.axes([0.15, 0.12, 0.70, 0.03])
    s_s = Slider(ax_s, "sigma", 0, R, valinit=0)
    s_y = Slider(ax_y, "y", 0.5, 3.0, valinit=2.0)

    def update(_):
        draw_state(ax3d, ax_r, ax_b, s_s.val, s_y.val)
        fig.canvas.draw_idle()

    s_s.on_changed(update)
    s_y.on_changed(update)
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
