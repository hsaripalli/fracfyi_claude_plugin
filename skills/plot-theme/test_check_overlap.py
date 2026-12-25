import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pytest  # noqa: E402

from check_overlap import assert_no_overlaps, find_overlaps  # noqa: E402


@pytest.fixture
def ax():
    fig, ax = plt.subplots(figsize=(6, 4), dpi=100)
    yield ax
    plt.close(fig)


def test_clean_figure_has_no_problems(ax):
    ax.plot([0, 1], [0, 0.2], label="data")
    ax.set_ylim(0, 1)
    ax.text(0.5, 0.9, "clear label")
    ax.legend(loc="upper left")
    assert find_overlaps(ax.figure) == []


def test_label_between_line_vertices_is_flagged(ax):
    ax.plot([0, 1], [0, 1], label="diag")
    ax.text(0.45, 0.48, "on the line")
    assert any("'on the line' overlaps Line2D 'diag'" in p for p in find_overlaps(ax.figure))


def test_label_on_scatter_marker_is_flagged(ax):
    ax.scatter([0.2, 0.8], [0.5, 0.5], s=40)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.annotate("mu1", (0.8, 0.5))
    assert any("'mu1' overlaps PathCollection" in p for p in find_overlaps(ax.figure))


def test_legend_on_fill_is_flagged_but_background_span_is_exempt(ax):
    x = np.linspace(0, 1, 50)
    ax.fill_between(x, 1.0, color="C0", label="area")
    ax.plot([0, 1], [-1, -1], label="off")
    ax.set_ylim(0, 1)
    ax.legend(loc="center")
    assert any("legend overlaps" in p for p in find_overlaps(ax.figure))

    fig, clean = plt.subplots(figsize=(6, 4), dpi=100)
    clean.axvspan(0, 1, color="0.9").set_gid("background")
    clean.plot([0, 0.1], [0, 0.1], label="corner")
    clean.set_xlim(0, 1)
    clean.set_ylim(0, 1)
    clean.legend(loc="center")
    assert find_overlaps(fig) == []
    plt.close(fig)


def test_data_outside_the_axes_limits_does_not_count(ax):
    ax.plot([0, 10], [5, 5])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.4, 0.5, "label")
    assert find_overlaps(ax.figure) == []


def test_colliding_texts_and_cut_off_text_are_flagged(ax):
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.3, 0.5, "first label")
    ax.text(0.32, 0.5, "second label")
    ax.figure.text(0.97, 0.5, "runs off the edge")
    problems = find_overlaps(ax.figure)
    assert any("'first label' overlaps text 'second label'" in p for p in problems)
    assert any("'runs off the edge' is cut off" in p for p in problems)


def test_crowded_tick_labels_are_flagged(ax):
    ax.set_xticks(np.arange(40))
    ax.set_xticklabels([f"label{i}" for i in range(40)])
    assert any("overlaps text 'label" in p for p in find_overlaps(ax.figure))


def test_assert_raises_with_the_list(ax):
    ax.plot([0, 1], [0, 1])
    ax.text(0.5, 0.5, "x")
    with pytest.raises(AssertionError, match="overlapping labels"):
        assert_no_overlaps(ax.figure)


def test_marker_only_series_has_no_phantom_segments(ax):
    ax.plot([0.0, 1.0], [0.0, 1.0], "o")
    ax.set_xlim(-0.1, 1.1)
    ax.set_ylim(-0.1, 1.1)
    ax.text(0.45, 0.48, "gap")
    assert find_overlaps(ax.figure) == []


def test_place_legend_avoids_data_that_default_spots_would_hit(ax):
    from check_overlap import place_legend

    x = np.linspace(0, 1, 200)
    ax.plot(x, np.full_like(x, 0.9), label="top band")
    ax.plot(x, np.full_like(x, 0.1), label="bottom band")
    ax.plot(np.full(50, 0.5), np.linspace(0, 1, 50), label="divider")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    place_legend(ax)
    assert not [p for p in find_overlaps(ax.figure) if "legend" in p]
