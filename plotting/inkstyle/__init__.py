"""Matplotlib style matching the website's "Ink" theme.

    import inkstyle
    inkstyle.use()              # light mode (or inkstyle.use("dark"))

    ax.plot(x, y)                                   # colours follow the fixed cycle
    ax.plot(x, y, color=inkstyle.COLORS["orange"])  # or pick one by name
    ax.imshow(z, cmap="ink")                        # sequential: magnitude
    ax.imshow(z, cmap="ink_div", vmin=-a, vmax=a)   # diverging: centred on zero

    inkstyle.style_guide()      # a reference sheet of everything above

Colour rules (so every post reads the same way):
  * Categorical colours are used in their fixed order. With more than 8 series, group the
    extras as "Other" or split the plot; don't invent new colours. On scatter plots, where
    any two points can sit side by side, use at most the first 3.
  * Always give 2 or more series a legend or direct labels. Never rely on colour alone.
  * `ink` is for magnitude (one hue, light to dark). `ink_div` is for signed data centred
    on a meaningful zero: set vmin = -vmax.
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

__all__ = ["use", "style_guide", "COLORS", "COLORS_DARK", "CYCLE", "CYCLE_DARK", "NEUTRALS", "NEUTRALS_DARK"]

_HERE = Path(__file__).parent

# Categorical palette: fixed order. Slot 1 is the site's indigo accent. Validated as
# colour-blind safe (protan/deutan separation) on white and on the dark surface.
COLORS = {
    "indigo":  "#4f46e5",
    "orange":  "#f47230",
    "aqua":    "#00b894",
    "yellow":  "#f2a600",
    "pink":    "#ee7fac",
    "green":   "#008a17",
    "blue":    "#257de0",
    "red":     "#ec4647",
}
# The same hues, stepped for the dark background
COLORS_DARK = {
    "indigo":  "#818cf8",
    "orange":  "#e76624",
    "aqua":    "#00a888",
    "yellow":  "#d28e05",
    "pink":    "#e24d8b",
    "green":   "#0aac23",
    "blue":    "#338ced",
    "red":     "#eb6263",
}
CYCLE = list(COLORS.values())
CYCLE_DARK = list(COLORS_DARK.values())

# Neutrals, matching the website's text and border colours (for annotations, reference lines…)
NEUTRALS = {
    "background": "#ffffff",
    "heading":    "#09090b",
    "text":       "#3f3f46",
    "muted":      "#71717a",
    "border":     "#d4d4d8",
    "grid":       "#ececef",
}
NEUTRALS_DARK = {
    "background": "#0b0b0e",
    "heading":    "#f4f4f5",
    "text":       "#a1a1aa",
    "muted":      "#8b8b94",
    "border":     "#3a3a44",
    "grid":       "#232329",
}

# Colormaps: built in OKLCH so lightness changes evenly along each map.
# Sequential: one hue (indigo), very light to very dark; the middle step is the site accent.
_INK = ["#f4f6ff", "#d5dcfe", "#b6c1ff", "#99a5ff", "#7d88ff", "#6567fd",
        "#5245f1", "#4133c8", "#302997", "#212263", "#13143c"]
# Diverging: orange <- light grey -> indigo, symmetric in lightness.
_INK_DIV = ["#7f3203", "#af4704", "#cb6f45", "#de9a7d", "#eec6b5", "#f3f3f3",
            "#c7cdf2", "#9ea8e7", "#7883d9", "#575cc8", "#3b30b6"]
# Diverging for dark backgrounds: dark-grey midpoint, bright ends.
_INK_DIV_DARK = ["#ffa47b", "#e18156", "#b36b4b", "#865540", "#5b4136", "#2e2e2e",
                 "#42465e", "#585f8d", "#717abe", "#8a95f0", "#adb8ff"]


def _register_colormaps():
    for name, stops in [("ink", _INK), ("ink_div", _INK_DIV), ("ink_div_dark", _INK_DIV_DARK)]:
        cmap = LinearSegmentedColormap.from_list(name, stops, N=256)
        for c in (cmap, cmap.reversed()):          # registers e.g. "ink" and "ink_r"
            if c.name not in mpl.colormaps:
                mpl.colormaps.register(c)


_register_colormaps()


def use(mode="light"):
    """Apply the website style to all following plots. `mode` is "light" or "dark"."""
    if mode not in ("light", "dark"):
        raise ValueError('mode must be "light" or "dark"')
    styles = [_HERE / "ink.mplstyle"]
    if mode == "dark":
        styles.append(_HERE / "ink-dark.mplstyle")
    plt.style.use([str(s) for s in styles])
    # Default colormap: light-to-dark on white; reversed on dark so "zero" fades into the background
    mpl.rcParams["image.cmap"] = "ink_r" if mode == "dark" else "ink"


def style_guide(mode="light", path=None):
    """Draw a reference sheet: palette, colormaps and example plots. Saves to `path` if given."""
    import numpy as np

    with plt.style.context([str(_HERE / "ink.mplstyle")] +
                           ([str(_HERE / "ink-dark.mplstyle")] if mode == "dark" else [])):
        colors = COLORS_DARK if mode == "dark" else COLORS
        neutral = NEUTRALS_DARK if mode == "dark" else NEUTRALS
        seq = "ink_r" if mode == "dark" else "ink"
        div = "ink_div_dark" if mode == "dark" else "ink_div"

        fig = plt.figure(figsize=(10, 8.6))
        gs = fig.add_gridspec(4, 2, height_ratios=[1.05, 0.32, 0.32, 2.4], hspace=0.08)

        # 1. Categorical swatches
        ax = fig.add_subplot(gs[0, :])
        ax.set_title("Categorical colours (use in this order)")
        for i, (name, hx) in enumerate(colors.items()):
            ax.add_patch(plt.Rectangle((i + 0.06, 0.38), 0.88, 0.62, color=hx, lw=0))
            ax.text(i + 0.08, 0.22, f"{i + 1}  {name}", fontsize=10, color=neutral["heading"], va="center")
            ax.text(i + 0.08, 0.02, hx, fontsize=9, color=neutral["muted"], va="center")
        ax.set_xlim(0, len(colors)); ax.set_ylim(-0.05, 1)
        ax.axis("off")

        # 2-3. Colormaps as colourbars
        grad = np.linspace(0, 1, 256)[None, :]
        for row, (cmap, label) in enumerate([(seq, f'Sequential: cmap="{seq}"'),
                                             (div, f'Diverging: cmap="{div}"')], start=1):
            ax = fig.add_subplot(gs[row, :])
            ax.imshow(grad, aspect="auto", cmap=cmap)
            ax.set_title(label, fontsize=10.5)
            ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
            for s in ax.spines.values():
                s.set_visible(False)

        # 4a. Example line plot (log-log, like a Monte Carlo convergence plot)
        ax = fig.add_subplot(gs[3, 0])
        N = np.logspace(2, 6, 13)
        rng = np.random.default_rng(3)
        for k, (lab, scale) in enumerate([("Plain MC", 1.0), ("Antithetic", 0.55), ("Control variate", 0.18)]):
            err = scale * 8 / np.sqrt(N) * np.exp(0.15 * rng.standard_normal(N.size))
            ax.loglog(N, err, "o-", label=lab, ms=5)
        ax.loglog(N, 8 / np.sqrt(N), "--", color=neutral["muted"], lw=1.2, label=r"$\propto N^{-1/2}$")
        ax.set_xlabel("Number of paths $N$")
        ax.set_ylabel("Mean absolute error")
        ax.set_title("Line plot")
        ax.legend()

        # 4b. Example heatmap with colourbar
        ax = fig.add_subplot(gs[3, 1])
        x = np.linspace(-3, 3, 200)
        X, Y = np.meshgrid(x, x)
        Z = np.sin(X) * np.cos(Y) * np.exp(-(X**2 + Y**2) / 8)
        lim = np.abs(Z).max()
        im = ax.pcolormesh(X, Y, Z, cmap=div, vmin=-lim, vmax=lim, shading="auto")
        ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_title("Heatmap + colourbar")
        ax.grid(False); ax.set_aspect("equal")
        cb = fig.colorbar(im, ax=ax, shrink=0.85)
        cb.outline.set_visible(False)
        cb.set_label(r"$\phi(x, y)$")

        if path is not None:
            fig.savefig(path)
        return fig
