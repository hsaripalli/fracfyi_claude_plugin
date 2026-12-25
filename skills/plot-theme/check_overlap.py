"""Find text that collides with plotted data, other text, or the figure edge in a matplotlib figure.

    from check_overlap import assert_no_overlaps, place_legend
    ...build the figure...
    place_legend(ax)          # instead of ax.legend(): first legend spot clear of data and text
    assert_no_overlaps(fig)   # raises with every collision listed; fix them and rerun
    fig.savefig(...)

Checked text: titles, axis labels, tick labels, annotations, fig.text, legends.
Checked data: lines (including the segments between vertices), scatter markers, fills, bars and other patches,
only where they are visible inside the axes. Mark a deliberate background (axvspan shading, a backdrop band)
with artist.set_gid("background") to exempt it.
"""

from __future__ import annotations

import numpy as np
from matplotlib.collections import Collection, PathCollection
from matplotlib.figure import Figure
from matplotlib.legend import Legend
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.text import Text
from matplotlib.transforms import Bbox

PAD_PX = 2.0
STEP_PX = 2.0


def _name(artist) -> str:
    if isinstance(artist, Legend):
        return "legend"
    if isinstance(artist, Text):
        return f"text {artist.get_text()!r}"
    label = artist.get_label()
    kind = type(artist).__name__
    return f"{kind} {label!r}" if label and not label.startswith("_") else kind


def _drawn_ticklabels(ax) -> list[Text]:
    def drawn(axis) -> list[Text]:
        lo, hi = sorted(axis.get_view_interval())
        span = (hi - lo) * 1e-9
        return [
            label
            for tick in axis.get_major_ticks() + axis.get_minor_ticks()
            if lo - span <= tick.get_loc() <= hi + span
            for label in (tick.label1, tick.label2)
            if label.get_visible()
        ]  # comprehension-ok: two labels per tick

    return drawn(ax.xaxis) + drawn(ax.yaxis)


def _texts(fig: Figure) -> list[tuple[object, Bbox]]:
    renderer = fig.canvas.get_renderer()
    candidates: list[object] = list(fig.texts)
    for ax in fig.axes:
        candidates += [ax.title, ax._left_title, ax._right_title, ax.xaxis.label, ax.yaxis.label, *ax.texts]
        candidates += _drawn_ticklabels(ax)
        if ax.get_legend() is not None:
            candidates.append(ax.get_legend())
    candidates += [lg for lg in fig.legends]
    out = []
    for a in candidates:
        if not a.get_visible() or (isinstance(a, Text) and not a.get_text().strip()):
            continue
        bb = a.get_window_extent(renderer)
        if bb.width > 0 and bb.height > 0:
            out.append((a, bb))
    return out


def _owner_axes(fig: Figure, artist) -> list:
    ax = None if artist in fig.texts else getattr(artist, "axes", None)
    return [ax] if ax is not None else fig.axes


def _densify(xy: np.ndarray) -> np.ndarray:
    xy = xy[np.all(np.isfinite(xy), axis=1)]
    if len(xy) < 2:
        return xy
    seg = np.diff(xy, axis=0)
    n = np.maximum(1, np.ceil(np.hypot(seg[:, 0], seg[:, 1]) / STEP_PX).astype(int))
    t = np.concatenate([np.arange(k) / k for k in n])
    start = np.repeat(xy[:-1], n, axis=0)
    return np.vstack([start + np.repeat(seg, n, axis=0) * t[:, None], xy[-1:]])


def _inside(points: np.ndarray, bb: Bbox, pad: float) -> bool:
    if points.size == 0:
        return False
    x, y = points[:, 0], points[:, 1]
    return bool(np.any((x >= bb.x0 - pad) & (x <= bb.x1 + pad) & (y >= bb.y0 - pad) & (y <= bb.y1 + pad)))


def _probe_points(bb: Bbox) -> np.ndarray:
    xs, ys = np.linspace(bb.x0, bb.x1, 7), np.linspace(bb.y0, bb.y1, 3)
    return np.array([(x, y) for x in xs for y in ys])


def _clip(points: np.ndarray, clip: Bbox) -> np.ndarray:
    if points.size == 0:
        return points.reshape(0, 2)
    x, y = points[:, 0], points[:, 1]
    return points[(x >= clip.x0) & (x <= clip.x1) & (y >= clip.y0) & (y <= clip.y1)]


def _axes_data(ax) -> tuple[list[tuple[str, np.ndarray, float]], list[tuple[str, object]]]:
    """Visible data of one axes in display pixels: point clouds with a pad, and filled paths."""
    clip = ax.get_window_extent()
    px_per_pt = ax.figure.dpi / 72
    clouds, areas = [], []
    for line in ax.lines:
        if not line.get_visible() or line.get_gid() == "background":
            continue
        xy = line.get_transform().transform(line.get_xydata())
        drawn_line = line.get_linestyle() not in ("None", "", " ")
        pts = _clip(_densify(xy) if drawn_line else xy, clip)
        marker = line.get_marker() not in (None, "None", "", " ")
        clouds.append((_name(line), pts, PAD_PX + (line.get_markersize() / 2 * px_per_pt if marker else 0.0)))
    for coll in ax.collections:
        if not coll.get_visible() or coll.get_gid() == "background":
            continue
        if isinstance(coll, PathCollection) and len(coll.get_offsets()):
            pts = _clip(coll.get_offset_transform().transform(coll.get_offsets()), clip)
            sizes = coll.get_sizes()
            radius = float(np.sqrt(sizes.max()) / 2 * px_per_pt) if len(sizes) else 0.0
            clouds.append((_name(coll), pts, PAD_PX + radius))
        elif isinstance(coll, Collection):
            areas += [(_name(coll), coll.get_transform().transform_path(path)) for path in coll.get_paths()]
    for patch in ax.patches:
        if patch.get_visible() and patch.get_gid() != "background":
            areas.append((_name(patch), patch.get_transform().transform_path(patch.get_path())))
    return clouds, areas


def _data_hits(ax, bb: Bbox, data) -> list[str]:
    clouds, areas = data
    hits = [name for name, pts, pad in clouds if _inside(pts, bb, pad)]
    probes = _clip(_probe_points(bb), ax.get_window_extent())
    if len(probes):
        hits += [name for name, path in areas if path.contains_points(probes).any()]
    return list(dict.fromkeys(hits))


def find_overlaps(fig: Figure) -> list[str]:
    """Every collision as a readable sentence. An empty list means the figure is clean."""
    fig.canvas.draw()
    texts = _texts(fig)
    data = {ax: _axes_data(ax) for ax in fig.axes}
    axis_texts = {ax: {id(t) for t in (ax.xaxis.label, ax.yaxis.label, *_drawn_ticklabels(ax))} for ax in fig.axes}
    fig_bb = fig.bbox
    problems = []
    for artist, bb in texts:
        if bb.x0 < fig_bb.x0 - 1 or bb.y0 < fig_bb.y0 - 1 or bb.x1 > fig_bb.x1 + 1 or bb.y1 > fig_bb.y1 + 1:
            problems.append(f"{_name(artist)} is cut off at the figure edge")
        for ax in _owner_axes(fig, artist):
            if id(artist) not in axis_texts[ax]:
                problems += [f"{_name(artist)} overlaps {hit}" for hit in _data_hits(ax, bb, data[ax])]
    for i, (a, bb_a) in enumerate(texts):
        for b, bb_b in texts[i + 1 :]:
            if bb_a.overlaps(bb_b):
                problems.append(f"{_name(a)} overlaps {_name(b)}")
    return list(dict.fromkeys(problems))


_LEGEND_LOCS = (
    "best", "upper right", "upper left", "lower left", "lower right",
    "center right", "center left", "upper center", "lower center", "center",
)


def place_legend(ax, **legend_kwargs) -> Legend:
    """Put the legend in the first standard spot that touches no data or text; outside the axes if none is free."""
    fig = ax.figure
    for loc in _LEGEND_LOCS:
        legend = ax.legend(loc=loc, **legend_kwargs)
        fig.canvas.draw()
        bb = legend.get_window_extent(fig.canvas.get_renderer())
        others = [t for t, tb in _texts(fig) if t is not legend and tb.overlaps(bb)]
        if not _data_hits(ax, bb, _axes_data(ax)) and not others:
            return legend
    return ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), borderaxespad=0.0, **legend_kwargs)


def assert_no_overlaps(fig: Figure) -> None:
    problems = find_overlaps(fig)
    if problems:
        raise AssertionError("Figure has overlapping labels:\n  " + "\n  ".join(problems))
