"""
swd_charts.py - matplotlib helpers that apply the "Storytelling with Data" style.

Style rules baked in (Knaflic, 2015):
  * grey base + ONE accent colour; everything not in the story is pushed to the background
  * no chart border, no gridlines (or very light), no legends: direct labels instead
  * action title top-left, subtitle/axis titles upper-left, small grey source line bottom-left
  * bars always start at zero; no pie / donut / 3D / secondary axis
  * horizontal text only, generous whitespace

Usage:
    import sys; sys.path.insert(0, "<skill>/scripts")
    import swd_charts as swd
    fig = swd.line_focus(x, {"Received": r, "Processed": p}, focus="Processed",
                         title="Backlog has grown since May", ...)
    swd.save(fig, "out.png")

Every function returns a matplotlib Figure.  Call `swd.save(fig, path)` (PNG, 200 dpi,
transparent=False, white background) - PNGs drop straight into python-pptx / pptxgenjs.
"""
from __future__ import annotations

import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

# ----------------------------------------------------------------- palettes
GREYS = dict(text="#4D4D4D", mid="#8C8C8C", light="#BFBFBF", rule="#E0E0E0", faint="#EFEFEF")
ACCENTS = dict(
    blue="#2E6FB7",      # default warm-professional accent
    black="#111111",     # clinical
    red="#B5342B",       # burnt red: problem / urgency
    orange="#E0792B",    # negative in a blue/orange pair
    green="#3C8D5A",     # positive (use with care; prefer blue)
    teal="#1B9AAA", pink="#E4458B",   # lively / lifestyle
)
LIGHT_BLUE = "#9DBBE0"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": GREYS["light"], "axes.labelcolor": GREYS["mid"],
    "xtick.color": GREYS["mid"], "ytick.color": GREYS["mid"],
    "figure.facecolor": "white", "axes.facecolor": "white",
    "axes.grid": False,
})

W, H = 10.0, 5.625  # 16:9 inches
SLIDE_MODE = False   # when True: no title/source drawn (they become native slide text), chart fills more of the canvas


def slide_mode(on: bool = True):
    """Chart-only PNGs (12.1 x 5.0 in canvas) to sit under a native slide title with a native footnote.
    Place at x=0.6 in, y=1.7 in, width=12.1 in on a 13.33 x 7.5 in slide; footnote at y=6.9 in."""
    global SLIDE_MODE
    SLIDE_MODE = bool(on)


# ----------------------------------------------------------------- helpers
def _accent(name_or_hex):
    return ACCENTS.get(name_or_hex, name_or_hex)


def new_fig(w=W, h=H, top=0.72, bottom=0.14, left=0.07, right=0.90):
    if SLIDE_MODE:                      # fits a 13.33 x 7.5 in slide under a native title: place at x=0.6, y=1.7, width=12.1
        w, h, top, bottom = 12.1, 5.0, 0.88, 0.09
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([left, bottom, right - left, top - bottom])
    return fig, ax


def add_text_block(fig, title=None, subtitle=None, source=None, left=0.07, title_size=20, wrap=72):
    """Action title (bold dark grey, top-left, auto-wrapped), subtitle below it, source footnote bottom-left."""
    if SLIDE_MODE:      # title + source live in native slide text boxes
        if subtitle:
            fig.text(left, 0.985, subtitle, ha="left", va="top", fontsize=12.5, color=GREYS["mid"])
        return
    y = 0.965
    if title:
        t = textwrap.fill(title, wrap)
        nlines = t.count("\n") + 1
        fig.text(left, y, t, ha="left", va="top", fontsize=title_size, fontweight="bold",
                 color=GREYS["text"], linespacing=1.15)
        y -= 0.068 * nlines + 0.012
    if subtitle:
        fig.text(left, y, subtitle, ha="left", va="top", fontsize=12.5, color=GREYS["mid"])
    if source:
        fig.text(left, 0.03, source, ha="left", va="bottom", fontsize=8.5, color=GREYS["light"])


def _ytitle(ax, text):
    """Y-axis title placed horizontally at the upper-left of the axes (read before the data)."""
    if text:
        ax.text(0, 1.035, text, transform=ax.transAxes, ha="left", va="bottom", fontsize=11, color=GREYS["mid"])


def _quiet_axes(ax, y_axis=True, x_axis=True, yfmt=None):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_visible(y_axis)
    ax.spines["bottom"].set_visible(x_axis)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GREYS["rule"])
    ax.tick_params(length=0, labelsize=10.5, colors=GREYS["mid"])
    if not y_axis:
        ax.set_yticks([])
    if yfmt:
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(yfmt))


def save(fig, path, dpi=200):
    fig.savefig(path, dpi=dpi, facecolor="white")
    plt.close(fig)
    return path


# ----------------------------------------------------------------- line
def line_focus(x, series: dict, focus, title=None, subtitle=None, source=None, accent="blue",
               ylabel=None, xlabel=None, ylim=None, yfmt=None, label_fmt="{:,.0f}",
               mark_points: dict | None = None, annotations: list | None = None,
               ref_lines: dict | None = None, forecast_from=None, secondary_focus=None,
               xtick_every=1):
    """Line chart, grey context lines, accent focus line(s), direct end labels.

    series          {name: list_of_values}
    focus           name (or list of names) drawn thick in the accent colour
    mark_points     {name: [index, ...]}  -> marker + value label on those points only
    annotations     [(x_index, y_value, "text", dx, dy)]  short callouts (accent-coloured)
    ref_lines       {"Goal": 50000}      thin grey horizontal context lines with a label
    forecast_from   index where forecast starts: dotted line + light shading after it
    """
    focus = [focus] if isinstance(focus, str) else list(focus)
    acc = _accent(accent)
    fig, ax = new_fig()
    n = len(x)
    xs = np.arange(n)
    for name, ys in series.items():
        is_f = name in focus
        color = acc if is_f else GREYS["light"]
        if secondary_focus and name in secondary_focus:
            color = LIGHT_BLUE
        lw = 3.2 if is_f else 1.6
        if forecast_from is not None and is_f:
            ax.plot(xs[: forecast_from + 1], ys[: forecast_from + 1], color=color, lw=lw, solid_capstyle="round")
            ax.plot(xs[forecast_from:], ys[forecast_from:], color=color, lw=lw * 0.7, ls=(0, (1, 2)))
        else:
            ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="round")
        # direct label at the end of line
        ax.text(n - 1 + 0.25, ys[-1], name, color=color if is_f else GREYS["mid"],
                fontsize=12 if is_f else 10.5, fontweight="bold" if is_f else "normal", va="center")
    if forecast_from is not None:
        ax.axvspan(forecast_from, n - 1, color=GREYS["faint"], zorder=0)
        ax.text((forecast_from + n - 1) / 2, ax.get_ylim()[1] if ylim is None else ylim[1], "FORECAST",
                ha="center", va="top", fontsize=9, color=GREYS["mid"])
    for name, idxs in (mark_points or {}).items():
        ys = series[name]
        col = acc if name in focus else GREYS["mid"]
        for i in idxs:
            ax.scatter([i], [ys[i]], s=46, color=col, zorder=5)
            ax.annotate(label_fmt.format(ys[i]), (i, ys[i]), textcoords="offset points",
                        xytext=(0, 9), ha="center", fontsize=10.5, color=col, fontweight="bold")
    for name, v in (ref_lines or {}).items():
        ax.axhline(v, color=GREYS["light"], lw=1, zorder=0)
        ax.text(0, v, f" {name}", color=GREYS["mid"], fontsize=10, va="bottom")
    for (i, yv, text, dx, dy) in (annotations or []):
        ax.annotate(text, (i, yv), xytext=(i + dx, yv + dy), fontsize=11, color=acc, va="center",
                    arrowprops=dict(arrowstyle="-", color=acc, lw=1))
    ax.set_xlim(-0.3, n - 1 + (1.9 if True else 0.3))
    if ylim:
        ax.set_ylim(*ylim)
    ax.set_xticks(xs[::xtick_every])
    ax.set_xticklabels([str(v) for v in list(x)[::xtick_every]])
    _quiet_axes(ax, y_axis=True, x_axis=True, yfmt=yfmt)
    _ytitle(ax, ylabel)
    if xlabel:
        ax.set_xlabel(xlabel, loc="left", color=GREYS["mid"], fontsize=11)
    add_text_block(fig, title, subtitle, source)
    return fig


# ----------------------------------------------------------------- bars
def hbar_focus(labels, values, highlight=None, sort=True, title=None, subtitle=None, source=None,
               accent="blue", value_fmt="{:,.0f}", show_axis=False, benchmark=None, benchmark_label=None):
    """Horizontal bar, sorted, grey bars + accent on highlighted labels, direct value labels, zero baseline."""
    highlight = set([highlight] if isinstance(highlight, str) else (highlight or []))
    pairs = list(zip(labels, values))
    if sort:
        pairs.sort(key=lambda p: p[1])            # smallest first -> largest at the TOP after barh
    labs, vals = zip(*pairs)
    acc = _accent(accent)
    fig, ax = new_fig(left=0.22)
    colors = [acc if (not highlight or l in highlight) else GREYS["light"] for l in labs]
    y = np.arange(len(labs))
    ax.barh(y, vals, color=colors, height=0.68)
    ax.set_xlim(0, max(vals) * 1.15)                # zero baseline always
    for yi, v, l in zip(y, vals, labs):
        c = acc if (not highlight or l in highlight) else GREYS["mid"]
        ax.text(v + max(vals) * 0.012, yi, value_fmt.format(v), va="center", fontsize=11,
                color=c, fontweight="bold" if (highlight and l in highlight) else "normal")
    if benchmark is not None:
        ax.axvline(benchmark, color=GREYS["mid"], lw=1, ls=(0, (3, 3)))
        ax.text(benchmark, len(labs) - 0.35, f" {benchmark_label or 'Benchmark'}", color=GREYS["mid"], fontsize=10, va="bottom")
    _quiet_axes(ax, y_axis=False, x_axis=show_axis)
    ax.set_yticks(y); ax.set_yticklabels(labs, fontsize=11.5)
    for t, l in zip(ax.get_yticklabels(), labs):
        t.set_color(GREYS["text"] if (not highlight or l in highlight) else GREYS["mid"])
        if highlight and l in highlight:
            t.set_fontweight("bold")
    if not show_axis:
        ax.set_xticks([])
    add_text_block(fig, title, subtitle, source)
    return fig


def vbar_focus(labels, values, highlight=None, title=None, subtitle=None, source=None, accent="blue",
               value_fmt="{:,.0f}", ylabel=None):
    """Vertical bars (few categories / periods). Zero baseline; direct labels; axis removed."""
    highlight = set([highlight] if isinstance(highlight, str) else (highlight or []))
    acc = _accent(accent)
    fig, ax = new_fig()
    x = np.arange(len(labels))
    cols = [acc if (not highlight or l in highlight) else GREYS["light"] for l in labels]
    ax.bar(x, values, color=cols, width=0.62)
    ax.set_ylim(0, max(values) * 1.15)
    for xi, v, l in zip(x, values, labels):
        ax.text(xi, v + max(values) * 0.015, value_fmt.format(v), ha="center", fontsize=11,
                color=acc if (not highlight or l in highlight) else GREYS["mid"],
                fontweight="bold" if (highlight and l in highlight) else "normal")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=11)
    _quiet_axes(ax, y_axis=False, x_axis=True)
    _ytitle(ax, ylabel)
    add_text_block(fig, title, subtitle, source)
    return fig


def paired_bars(categories, before, after, before_label="Before", after_label="After", highlight=None,
                title=None, subtitle=None, source=None, accent="blue", value_fmt="{:.0f}%"):
    """Before/after bars per category on a common baseline (pie replacement for pre/post surveys)."""
    highlight = set([highlight] if isinstance(highlight, str) else (highlight or []))
    acc = _accent(accent)
    fig, ax = new_fig()
    x = np.arange(len(categories)); w = 0.36
    ax.bar(x - w / 2, before, w, color=GREYS["light"])
    ax.bar(x + w / 2, after, w, color=[acc if (not highlight or c in highlight) else LIGHT_BLUE for c in categories])
    for xi, b, a in zip(x, before, after):
        ax.text(xi - w / 2, b + 0.6, value_fmt.format(b), ha="center", fontsize=10.5, color=GREYS["mid"])
        ax.text(xi + w / 2, a + 0.6, value_fmt.format(a), ha="center", fontsize=10.5, color=acc, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(categories, fontsize=11)
    ax.set_ylim(0, max(max(before), max(after)) * 1.18)
    _quiet_axes(ax, y_axis=False, x_axis=True)
    ax.text(0.0, 1.04, f"■ {before_label}", transform=ax.transAxes, color=GREYS["light"], fontsize=11, va="bottom")
    ax.text(0.22, 1.04, f"■ {after_label}", transform=ax.transAxes, color=acc, fontsize=11, fontweight="bold", va="bottom")
    add_text_block(fig, title, subtitle, source)
    return fig


def stacked100_hbar(categories, series: dict, colors: list | None = None, title=None, subtitle=None,
                    source=None, label_min=6, accent="blue"):
    """100% stacked horizontal bars (Likert). Series order = left (negative) -> right (positive).
    Default colours: orange/light-orange for negative end, grey neutral, light-blue/blue for positive."""
    names = list(series.keys())
    k = len(names)
    if colors is None:
        base = ["#E0792B", "#F2B785", "#D9D9D9", LIGHT_BLUE, _accent(accent)]
        colors = base if k == 5 else [plt.cm.Blues(0.25 + 0.6 * i / max(k - 1, 1)) for i in range(k)]
    data = np.array([series[n] for n in names], dtype=float)
    data = data / data.sum(axis=0, keepdims=True) * 100
    fig, ax = new_fig(left=0.20)
    y = np.arange(len(categories))[::-1]
    left = np.zeros(len(categories))
    for i, n in enumerate(names):
        ax.barh(y, data[i], left=left, color=colors[i], height=0.62)
        for yi, l, v in zip(y, left, data[i]):
            if v >= label_min:
                tc = "white" if i in (0, k - 1) else GREYS["text"]
                ax.text(l + v / 2, yi, f"{v:.0f}%", ha="center", va="center", fontsize=10.5, color=tc)
        left += data[i]
    ax.set_xlim(0, 100)
    _quiet_axes(ax, y_axis=False, x_axis=False)
    ax.set_yticks(y); ax.set_yticklabels(categories, fontsize=11.5, color=GREYS["text"])
    ax.set_xticks([0, 20, 40, 60, 80, 100]); ax.set_xticklabels([f"{t}%" for t in (0, 20, 40, 60, 80, 100)])
    ax.xaxis.tick_top(); ax.tick_params(axis="x", labelsize=10, colors=GREYS["mid"])
    # legend words sit directly above the axis scale, coloured like their segments (no separate legend box)
    xpos = 0.0
    for i, n in enumerate(names):
        ax.text(xpos, 1.14, n, transform=ax.transAxes, color=colors[i] if i != 2 else GREYS["mid"],
                fontsize=10.5, fontweight="bold", va="bottom")
        xpos += 0.052 + 0.0105 * len(n)
    add_text_block(fig, title, None, source)
    return fig


# ----------------------------------------------------------------- slope, waterfall, scatter
def slopegraph(labels, left_vals, right_vals, left_title="2014", right_title="2015", highlight=None,
               title=None, subtitle=None, source=None, accent="blue", fmt="{:.0f}%"):
    highlight = set([highlight] if isinstance(highlight, str) else (highlight or []))
    acc = _accent(accent)
    fig, ax = new_fig(left=0.05, right=0.95)
    ax.set_xlim(-1.6, 2.6)
    for lab, a, b in zip(labels, left_vals, right_vals):
        hl = (not highlight) or lab in highlight
        c = acc if (hl and highlight) else (acc if not highlight else GREYS["light"])
        lw = 3 if (highlight and lab in highlight) else 1.8
        ax.plot([0, 1], [a, b], color=c, lw=lw, marker="o", ms=6 if (highlight and lab in highlight) else 4)
        tc = c if (highlight and lab in highlight) else GREYS["mid"]
        fw = "bold" if (highlight and lab in highlight) else "normal"
        ax.text(-0.06, a, f"{lab}  {fmt.format(a)}", ha="right", va="center", fontsize=11, color=tc, fontweight=fw)
        ax.text(1.06, b, fmt.format(b), ha="left", va="center", fontsize=11, color=tc, fontweight=fw)
    ax.text(0, ax.get_ylim()[1] * 1.0, left_title, ha="center", va="bottom", fontsize=12, color=GREYS["text"], fontweight="bold")
    ax.text(1, ax.get_ylim()[1] * 1.0, right_title, ha="center", va="bottom", fontsize=12, color=GREYS["text"], fontweight="bold")
    ax.axis("off")
    add_text_block(fig, title, subtitle, source)
    return fig


def waterfall(steps, title=None, subtitle=None, source=None, accent="blue", value_fmt="{:+,.0f}", total_fmt="{:,.0f}"):
    """steps: [("Beginning HC", 100, "total"), ("Hires", 30, "delta"), ("Exits", -10, "delta"), ("Ending HC", None, "total")]
    A 'total' step with value None is computed as the running sum."""
    acc = _accent(accent)
    fig, ax = new_fig()
    run = 0; bottoms = []; heights = []; colors = []; labels = []
    for name, v, kind in steps:
        if kind == "total":
            if v is None:
                v = run
            run = v; bottoms.append(0); heights.append(v); colors.append(acc); labels.append(total_fmt.format(v))
        else:
            start = run; run += v
            bottoms.append(min(start, run)); heights.append(abs(v))
            colors.append(GREYS["mid"] if v >= 0 else ACCENTS["orange"]); labels.append(value_fmt.format(v))
    x = np.arange(len(steps))
    ax.bar(x, heights, bottom=bottoms, color=colors, width=0.62)
    for xi, b, h, lab, (_, _, kind) in zip(x, bottoms, heights, labels, steps):
        ax.text(xi, b + h + max(heights) * 0.02, lab, ha="center", fontsize=11.5, fontweight="bold", color=GREYS["text"])
    ax.set_xticks(x); ax.set_xticklabels([s[0] for s in steps], fontsize=10.5)
    ax.set_ylim(0, max(b + h for b, h in zip(bottoms, heights)) * 1.18)
    _quiet_axes(ax, y_axis=False, x_axis=True)
    add_text_block(fig, title, subtitle, source)
    return fig


def scatter_focus(x, y, highlight_mask=None, avg_x=None, avg_y=None, xlabel=None, ylabel=None, title=None,
                  subtitle=None, source=None, accent="orange", point_labels: dict | None = None,
                  quadrant_labels: dict | None = None):
    """Scatter: grey points for context, accent for highlighted points; labelled average lines.
    quadrant_labels {"tr": "High satisfaction, many issues", ...}"""
    x = np.asarray(x); y = np.asarray(y)
    mask = np.zeros(len(x), bool) if highlight_mask is None else np.asarray(highlight_mask, bool)
    acc = _accent(accent)
    fig, ax = new_fig()
    ax.scatter(x[~mask], y[~mask], s=48, color=GREYS["light"], zorder=3)
    ax.scatter(x[mask], y[mask], s=62, color=acc, zorder=4)
    if avg_y is not None:
        ax.axhline(avg_y, color=GREYS["mid"], lw=1, ls=(0, (3, 3))); ax.text(ax.get_xlim()[1], avg_y, " AVG", color=GREYS["mid"], va="center", fontsize=10)
    if avg_x is not None:
        ax.axvline(avg_x, color=GREYS["mid"], lw=1, ls=(0, (3, 3)))
    for i, t in (point_labels or {}).items():
        ax.annotate(t, (x[i], y[i]), xytext=(8, 6), textcoords="offset points", fontsize=10.5, color=acc if mask[i] else GREYS["mid"])
    pos = {"tl": (0.02, 0.97, "left", "top"), "tr": (0.98, 0.97, "right", "top"), "bl": (0.02, 0.03, "left", "bottom"), "br": (0.98, 0.03, "right", "bottom")}
    for q, t in (quadrant_labels or {}).items():
        px, py, ha, va = pos[q]
        ax.text(px, py, t, transform=ax.transAxes, ha=ha, va=va, fontsize=11, color=acc, fontweight="bold")
    _quiet_axes(ax)
    if xlabel:
        ax.set_xlabel(xlabel, loc="left", color=GREYS["mid"], fontsize=11)
    _ytitle(ax, ylabel)
    add_text_block(fig, title, subtitle, source)
    return fig


# ----------------------------------------------------------------- big number, heatmap, small multiples
def big_number(number, text, sub=None, title=None, accent="blue", source=None, number_size=110):
    """'Simple text' slide: one huge number + a few words."""
    acc = _accent(accent)
    fig = plt.figure(figsize=(W, H))
    fig.text(0.08, 0.60, number, fontsize=number_size, fontweight="bold", color=acc, va="center")
    fig.text(0.08, 0.40, textwrap.fill(text, 52), fontsize=24, color=GREYS["text"], va="top", linespacing=1.25)
    if sub:
        fig.text(0.08, 0.14, sub, fontsize=14, color=GREYS["mid"], va="top")
    add_text_block(fig, title, None, source)
    return fig


def heatmap_table(row_labels, col_labels, data, title=None, subtitle=None, source=None, accent="blue", fmt="{:.0f}%",
                  highlight_cells: list | None = None):
    """Table with single-hue saturation (higher = darker) + LOW-HIGH key."""
    data = np.asarray(data, float)
    fig, ax = new_fig(left=0.18, right=0.80)
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("swd", ["#F1F6FB", _accent(accent)])
    norm = matplotlib.colors.Normalize(vmin=data.min(), vmax=data.max())
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v = data[i, j]
            ax.add_patch(Rectangle((j, -i - 1), 1, 1, color=cmap(norm(v)), ec="white", lw=2))
            ax.text(j + 0.5, -i - 0.5, fmt.format(v), ha="center", va="center", fontsize=11,
                    color="white" if norm(v) > 0.55 else GREYS["text"],
                    fontweight="bold" if highlight_cells and (i, j) in highlight_cells else "normal")
    ax.set_xlim(0, data.shape[1]); ax.set_ylim(-data.shape[0], 0)
    ax.set_xticks(np.arange(data.shape[1]) + 0.5); ax.set_xticklabels(col_labels, fontsize=11)
    ax.xaxis.tick_top()
    ax.set_yticks(-np.arange(data.shape[0]) - 0.5); ax.set_yticklabels(row_labels, fontsize=11, color=GREYS["text"])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    fig.text(0.82, 0.70, "LOW – HIGH", fontsize=9.5, color=GREYS["mid"])
    add_text_block(fig, title, subtitle, source)
    return fig


def small_multiples(x, series: dict, focus_map: dict | None = None, ncols=1, title=None, subtitle=None, source=None,
                    accent="blue", shared_ylim=None):
    """One panel per series, IDENTICAL axes, each panel's line in accent with the others as faint context."""
    names = list(series.keys()); n = len(names)
    nrows = int(np.ceil(n / ncols))
    acc = _accent(accent)
    fig, axes = plt.subplots(nrows, ncols, figsize=(W, H), sharex=True, sharey=True)
    axes = np.atleast_1d(axes).ravel()
    allv = np.concatenate([np.asarray(v, float) for v in series.values()])
    ylim = shared_ylim or (0, allv.max() * 1.15)
    for ax, name in zip(axes, names):
        for other, v in series.items():
            if other != name:
                ax.plot(range(len(x)), v, color="#E4E4E4", lw=1.2)
        ax.plot(range(len(x)), series[name], color=acc, lw=2.8)
        ax.set_ylim(*ylim)
        ax.text(0.0, 1.02, name, transform=ax.transAxes, fontsize=11.5, color=acc, fontweight="bold", va="bottom")
        ax.text(len(x) - 1, series[name][-1], f" {series[name][-1]:,.0f}", fontsize=10, color=acc, va="center")
        _quiet_axes(ax, y_axis=False, x_axis=False)
        ax.set_xlim(-0.2, len(x) - 0.2)
    for ax in axes[n:]:
        ax.axis("off")
    axes[min(n, len(axes)) - 1].spines["bottom"].set_visible(True)
    axes[min(n, len(axes)) - 1].set_xticks(range(len(x))); axes[min(n, len(axes)) - 1].set_xticklabels([str(v) for v in x], fontsize=10)
    fig.subplots_adjust(top=0.72, bottom=0.14, left=0.07, right=0.90, hspace=0.45)
    add_text_block(fig, title, subtitle, source)
    return fig


if __name__ == "__main__":
    print(__doc__)
