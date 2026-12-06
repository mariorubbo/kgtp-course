"""The drawings of module 8, kept out of the lesson.

    from pictures import thread

Same arrangement as modules 5, 6 and 7: what belongs in a cell is *which data*
is drawn, not the geometry that places a label. The graph drawings are SVG built
here by hand, as in modules 5 and 6, so the lesson needs nothing installed to
see them.

Nothing in this file knows the names in the cluster it draws. `thread` is handed
the rows of the query above it and works the structure out: a record with one
neighbour hangs from something, the record those neighbours all name is what
they hang from, and the rest is the core. Hard-code the shape and the picture
keeps saying what the graph said the day it was written.
"""

from __future__ import annotations

# One colour carries meaning here and the rest stay out of the way: orange is
# the record the section is about, every other record is the same grey. A second
# hue would ask the reader to work out what it meant.
ORANGE = "#FFA500"
FADED = "#c2cedd"
INK = "#16212A"
GREY = "#B9C4CC"
NOTE = "#5C6B73"

# Every record and every company is drawn this big, in every figure. A node
# drawn larger reads as the more important one, and in these drawings none of
# them is: what differs between nodes is their colour and what hangs off them.
NODE_R = 16
GREEN = "#2E7D32"


def xml(text):
    """Escape for SVG. A raw `&` does not draw badly -- it stops the drawing."""
    return (str(text).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;"))


def _t(x, y, body, *, size=12.5, anchor="start", colour=INK, weight=400, mono=False):
    # Attribute order is not free: tools/check_figures.py reads x, y,
    # text-anchor and font-size in this sequence, and a label it cannot parse is
    # a label it cannot report as overlapping.
    family = "IBM Plex Mono, monospace" if mono else "Archivo, system-ui, sans-serif"
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-family="{family}" font-weight="{weight}" fill="{colour}">'
            f'{xml(body)}</text>')


def _line(x1, y1, x2, y2, colour=FADED, width=1.6, dashed=False):
    dash = ' stroke-dasharray="4 3"' if dashed else ""
    return (f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
            f'stroke="{colour}" stroke-width="{width}"{dash}/>')


def _node(x, y, r, fill, label, *, dashed=False):
    stroke = f' stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"' if dashed else ""
    circle = (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" '
              f'fill="{"none" if dashed else fill}"{stroke}/>')
    text = _t(x, y + 4, label, size=12.5, anchor="middle",
              colour=INK if dashed else "#FFFFFF", weight=600) if label else ""
    return circle + text


# One panel's geometry. The core sits in a square so that all six of its
# internal edges can be drawn -- in a column the skip edges would run through
# the nodes they pass. The top row is labelled above and the bottom row below,
# so that no label sits where the six diagonals run.
# The two rows sit further apart than the drawing needs, so that the edges
# running from them to the bridge diverge enough to leave a gap for the
# bridge's own label. Closer together, that label has nowhere to go that is
# not crossed by a line.
CORE = [(180, 192), (370, 192), (180, 374), (370, 374)]
BRIDGE = (500, 275)
PENDANT = [(590, 190), (590, 275), (590, 360)]
PANEL = 820
R = 18


def _entity(x0, y0, x1, y1, label):
    """The resolved person, drawn as what encloses its records.

    A box rather than a ninth node: the claim is which records belong together,
    and edges converging on one more circle draws the bookkeeping instead.
    """
    return (f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" '
            f'height="{y1 - y0:.0f}" rx="14" fill="#F7F9FB" '
            f'stroke="#9FB3C8" stroke-width="1.2" stroke-dasharray="6 4"/>'
            + _t(x0 + 12, y0 + 20, label, size=12.5, colour=NOTE, weight=600))


def _label(x, y, record, anchor="middle"):
    """A record's name, and under it the two things that identify it.

    The `licenses:` prefix is dropped: it is the same on every row, and at this
    spacing carrying it eight times makes neighbouring labels overlap. A record
    with no employer carries the file it came from instead, which is the thing
    that distinguishes it.
    """
    where = record["employer"].replace("licenses:", "")
    if where == "\u2014":
        where = record["source"]
    return (_t(x, y, record["record"], size=12.5, anchor=anchor, weight=600)
            + _t(x, y + 14, f'(id {record["id"]} · {where})',
                 size=12.5, anchor=anchor, colour=NOTE, mono=True))


def _panel(dx, core, bridge, pendants, title, *, drop_bridge=False):
    out = [_t(dx + 40, 40, title, size=13.0, weight=600)]
    bx, by = BRIDGE[0] + dx, BRIDGE[1]

    if drop_bridge:
        out.append(_entity(dx + 60, 112, dx + 470, 452, "Person"))
        for x, y in PENDANT:
            out.append(_entity(x + dx - 34, y - 46, x + dx + 204, y + 34, "Person"))
    else:
        out.append(_entity(dx + 60, 112, dx + 816, 452, "Person — one entity"))

    for i, (x, y) in enumerate(CORE):
        for j, (x2, y2) in enumerate(CORE):
            if i < j:
                out.append(_line(x + dx, y, x2 + dx, y2, FADED, 1.4))
    if not drop_bridge:
        for x, y in CORE:
            out.append(_line(x + dx, y, bx, by, FADED))
        for x, y in PENDANT:
            out.append(_line(bx, by, x + dx, y, ORANGE))

    for (x, y), record in zip(CORE, core):
        out.append(_node(x + dx, y, R, GREY, ""))
        top = y == CORE[0][1]
        out.append(_label(x + dx, y - 44 if top else y + 40, record))
    out.append(_node(bx, by, R + 3, ORANGE, "", dashed=drop_bridge))
    if drop_bridge:
        out.append(_t(bx, by + 36, "gone", size=12.5, anchor="middle", colour=NOTE))
    else:
        # Carried below on a leader, in the one band of this figure no line
        # crosses. Every other place for it is taken: under the node the fan of
        # orange edges runs through it, to the left it crosses the right-hand
        # side of the square, to the right it lands on a pendant node. The
        # leader is what keeps it attached -- and it keeps the same two lines
        # as every other node, because a shorter label here reads as a
        # different kind of thing.
        out.append(_line(bx, by + 34, bx + 60, by + 128, "#C7D2DC", 1.2,
                         dashed=True))
        out.append(_label(bx + 60, by + 150, bridge))
    for (x, y), record in zip(PENDANT, pendants):
        out.append(_node(x + dx, y, R, GREY, ""))
        out.append(_label(x + dx + 28, y, record, anchor="start"))
    return out


def thread(rows):
    """Draw a resolved person as the records it is made of, twice.

    Left: one entity, and the similarity edges the pipeline wrote inside it.
    Right: the same records once the one they all hang from is gone, and the
    four entities that are left. The difference between the two panels is the
    whole claim of the section, so it is drawn rather than asserted.
    """
    pendants = [r for r in rows if len(r["similar_to"]) == 1]
    if not pendants:
        raise ValueError("no record hangs by a single edge: nothing to show")
    held_by = {r["similar_to"][0] for r in pendants}
    if len(held_by) != 1:
        raise ValueError(f"the pendants name {len(held_by)} different records")
    # Popped once, into a name: inside the generator below it is re-evaluated
    # per row, and the second row finds the set empty.
    holder = held_by.pop()
    bridge = next(r for r in rows if r["record"] == holder)
    core = [r for r in rows if r is not bridge and r not in pendants]
    # Sorted by employer so that two records filed at the same business land
    # next to each other.
    core.sort(key=lambda r: (r["employer"], r["id"]))
    if len(core) != len(CORE) or len(pendants) != len(PENDANT):
        raise ValueError(f"this layout draws {len(CORE)} core and "
                         f"{len(PENDANT)} hanging records, not "
                         f"{len(core)} and {len(pendants)}")

    body = _panel(0, core, bridge, pendants,
                  "as resolved today — 8 records, 1 person")
    body += _panel(PANEL, core, bridge, pendants,
                   "that one record gone — the same 8 records, 4 persons",
                   drop_bridge=True)
    body.append(_line(PANEL, 70, PANEL, 530, "#E3E8EE", 1))
    width, height = 2 * PANEL, 560
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="100%" role="img">'
            f'<rect width="{width}" height="{height}" fill="#FFFFFF"/>'
            + "".join(body) + "</svg>")


# ---------------------------------------------------------------------------
# The three shapes a new record can take. These are schematic: the section
# before them showed one of the three in the graph itself, and what these add
# is the other two, which no single cluster can show at once.

ARRIVAL_W, ARRIVAL_H = 1360, 250
BOX_TOP, BOX_BOTTOM, ROW = 62, 158, 112


def _group(x, kinds, *, label, names=()):
    """One entity box with its records inside, left edge at x. Returns the SVG
    and the x it ends at, so the caller never counts pixels itself.

    The nodes stand further apart once they carry names: at the spacing a bare
    circle needs, two names written under adjacent circles overlap.
    """
    step = 112 if names else 44
    width = step * len(kinds) + 36
    out = [f'<rect x="{x}" y="{BOX_TOP}" width="{width}" height="{BOX_BOTTOM - BOX_TOP}" '
           f'rx="12" fill="#F7F9FB" stroke="#9FB3C8" stroke-width="1.2" '
           f'stroke-dasharray="6 4"/>']
    for i, kind in enumerate(kinds):
        cx = x + 18 + step / 2 + step * i
        out.append(_node(cx, ROW, NODE_R, ORANGE if kind == "new" else GREY, ""))
        if i < len(names) and names[i]:
            out.append(_t(cx, ROW + 34, names[i], size=12.5, anchor="middle",
                          colour=INK if kind == "new" else NOTE,
                          weight=600 if kind == "new" else 400))
    out.append(_t(x + width / 2, 212, label, size=12.5, anchor="middle", colour=NOTE))
    return out, x + width


def _arrow(x, y, length=46):
    return (f'<line x1="{x}" y1="{y}" x2="{x + length}" y2="{y}" '
            f'stroke="#9FB3C8" stroke-width="1.6"/>'
            f'<path d="M {x + length} {y} L {x + length - 8} {y - 5} '
            f'L {x + length - 8} {y + 5} z" fill="#9FB3C8"/>')


def _arrival(title, before, after, *, before_note, after_note, names=None):
    names = names or {}
    body = [_t(40, 34, title, size=13.0, weight=600)]
    x = 40
    for i, kinds in enumerate(before):
        part, x = _group(x, kinds, label=before_note if i == 0 else "",
                         names=names.get(("before", i), ()))
        body += part
        x += 22
    body.append(_arrow(x + 10, ROW))
    x += 76
    for i, kinds in enumerate(after):
        part, x = _group(x, kinds, label=after_note if i == 0 else "",
                         names=names.get(("after", i), ()))
        body += part
        x += 22
    # Sized from what was laid out, but never narrower than the widest of these
    # three: they are published one under the other across the full line, so a
    # narrower canvas is blown up to fill it and its nodes come out larger than
    # the identical nodes in the figure above.
    width = max(x + 60, ARRIVAL_W)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {width} {ARRIVAL_H}" width="100%" role="img">'
            f'<rect width="{width}" height="{ARRIVAL_H}" fill="#FFFFFF"/>'
            + "".join(body) + "</svg>")


def bridges():
    """A record resembling records in two entities that did not resemble each
    other. Real names, and a real cluster: Lisa and Elsa are two women, and the
    graph holds them as one person because a third record is spelled Elisa."""
    return _arrival("1 — it bridges: two persons become one",
                    [["old", "old"], ["old", "old"]],
                    [["old", "old", "new", "old", "old"]],
                    before_note="2 persons", after_note="1 person",
                    names={("before", 0): ("Lisa Torres", "Lisa M Torres"),
                           ("before", 1): ("Elsa Torres", "Elsa D Torres"),
                           ("after", 0): ("Lisa Torres", "Lisa M Torres",
                                          "Elisa Torres",
                                          "Elsa Torres", "Elsa D Torres")})


def joins():
    """A record resembling records in one entity and nothing else. The entity
    gains a record and keeps its identity -- the uncontroversial case."""
    return _arrival("2 — it joins: one person gains a record",
                    [["old", "old"]],
                    [["old", "old", "new"]],
                    before_note="1 person", after_note="1 person",
                    names={("before", 0): ("Stephanie Cook", "Stephanie J Cook"),
                           ("after", 0): ("Stephanie Cook", "Stephanie J Cook",
                                          "Stephanie J Cook")})


def alone():
    """A record resembling nothing. It becomes an entity of its own -- the
    majority case here, and the only one that costs nothing to get right."""
    return _arrival("3 — it stands alone: a new person appears",
                    [["old", "old"]],
                    [["old", "old"], ["new"]],
                    before_note="1 person", after_note="2 persons",
                    names={("before", 0): ("Stephanie Cook", "Stephanie J Cook"),
                           ("after", 0): ("Stephanie Cook", "Stephanie J Cook"),
                           ("after", 1): ("Javier Acosta",)})


def _curve(x1, y1, x2, y2, depth, colour, dashed=True):
    mid = (x1 + x2) / 2
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    return (f'<path d="M {x1} {y1} C {x1} {y1 + depth} {x2} {y2 + depth} {x2} {y2}" '
            f'fill="none" stroke="{colour}" stroke-width="1.6"{dash}/>')


def pairs():
    """Precision and recall, counted on pairs of records.

    Two rows over the same five records in the same places: what the answer key
    says above, what one pass of the pipeline did below. Drawn as two rows and
    not one because the quantities being compared are two sets of pairs, and
    laid over each other the lines of one are read as the lines of the other.

    The numbers in the fractions are the lines in the drawing: a reader can
    count them, which is the only reason this exists rather than a definition.
    """
    X = [140, 250, 360, 520, 630]
    TRUTH, GUESS = 148, 320
    body = [_t(40, 36, "The answer key, and what the pipeline made of it",
               size=13.0, weight=600)]

    def row(y, groups, label):
        out = [_t(40, y - 52, label, size=12.5, weight=600, colour=NOTE)]
        for x0, x1 in groups:
            out.append(f'<rect x="{x0}" y="{y - 40}" width="{x1 - x0}" height="80" '
                       f'rx="12" fill="#F7F9FB" stroke="#9FB3C8" stroke-width="1.2" '
                       f'stroke-dasharray="6 4"/>')
        return out

    body += row(TRUTH, ((108, 392), (488, 662)),
                "the answer key — two people, and the 4 pairs they owe")
    body += row(GUESS, ((108, 282), (328, 552), (598, 662)),
                "what the pipeline merged — 2 pairs")

    # Above: every pair the key asks for. Below: the two the pipeline made.
    for a, b in ((0, 1), (1, 2)):
        body.append(_line(X[a], TRUTH, X[b], TRUTH, GREY, 2.2))
    body.append(_curve(X[0], TRUTH, X[2], TRUTH, 46, GREY, dashed=False))
    body.append(_line(X[3], TRUTH, X[4], TRUTH, GREY, 2.2))
    body.append(_line(X[0], GUESS, X[1], GUESS, GREEN, 2.4))
    body.append(_line(X[2], GUESS, X[3], GUESS, ORANGE, 2.4))

    for y in (TRUTH, GUESS):
        for x, who in zip(X, "AAABB"):
            body.append(_node(x, y, NODE_R, GREY, ""))
            body.append(_t(x, y + 5, who, size=12.5, anchor="middle",
                           colour="#FFFFFF", weight=600))

    body.append(_t(720, 140, "merged, and right", size=12.5))
    body.append(_line(690, 136, 712, 136, GREEN, 2.4))
    body.append(_t(720, 166, "merged, and wrong", size=12.5))
    body.append(_line(690, 162, 712, 162, ORANGE, 2.4))

    body.append(_t(140, 418, "precision = 1 / (1 + 1) = 0.50", size=13, weight=600))
    body.append(_t(140, 437, "of the 2 pairs it merged, 1 was right",
                   size=12.5, colour=NOTE))
    body.append(_t(560, 418, "recall = 1 / (1 + 3) = 0.25", size=13, weight=600))
    body.append(_t(560, 437, "of the 4 pairs it owed, it found 1",
                   size=12.5, colour=NOTE))
    # The two in one number, so that thirty days fit on one chart -- with the
    # formula, because "combined" does not say how, and how is the whole reason
    # the number behaves as it does.
    body.append(_t(140, 476, "F1  =  2 × (precision × recall) / (precision + recall)"
                             "  =  2 × (0.50 × 0.25) / 0.75  =  0.33",
                   size=13, weight=600))
    body.append(_t(140, 495, "the harmonic mean, which sits nearer the smaller of "
                             "the two: one good half cannot carry a bad one",
                   size=12.5, colour=NOTE))
    body.append(_t(40, 530, "A node carries the person it truly belongs to; a box "
                            "is a grouping. Same five records in both rows.",
                   size=12.5, colour=NOTE))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 556" '
            f'width="100%" role="img"><rect width="1060" height="556" '
            f'fill="#FFFFFF"/>' + "".join(body) + "</svg>")


# ---------------------------------------------------------------------------
# Quality over time. These are charts rather than drawings, so matplotlib --
# the same split module 7 uses: structure in SVG, measurements in matplotlib.

import matplotlib.pyplot as plt

# Ask the notebook for vector output here rather than relying on the `%config`
# line in the lesson: set only there, a kernel that starts without it renders
# these as bitmaps, and bitmap text at this size comes out ragged.
try:
    from matplotlib_inline.backend_inline import set_matplotlib_formats

    set_matplotlib_formats("svg")
except Exception:            # not a notebook, or a shell without a GUI loop
    pass

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Archivo", "Helvetica Neue", "DejaVu Sans"],
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "figure.dpi": 150,
    "savefig.dpi": 200,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.edgecolor": "#B9C4CC",
    "axes.grid": True,
    "axes.axisbelow": True,
    "grid.color": "#DCE3EA",
    "grid.linewidth": .8,
    "savefig.bbox": "tight",
})

NEVER, ONCE, EVERY = "#D1495B", "#2563EB", "#2E7D32"
COLOUR = {"norebuild": NEVER, "day29": ONCE, "daily": EVERY}


def _frame(ax, title, *, ylabel="F1", unit_scale=True):
    """Common furniture. `unit_scale=False` for axes that are not an F1: the
    fixed ticks below are a FixedLocator, and a later `locator_params` cannot
    override it -- the axis comes out blank instead."""
    ax.set_title(title, fontsize=11, loc="left", pad=12, color=INK)
    ax.set_xlabel("day of the simulation")
    ax.set_ylabel(ylabel)
    if unit_scale:
        ax.set_ylim(0, 1.02)
        ax.set_yticks([0, .25, .5, .75, 1])
    ax.grid(axis="x", visible=False)
    ax.tick_params(length=0, colors="#5C6B73")


def _done(fig):
    """Hand back a figure the notebook shows exactly once.

    The inline backend flushes every figure still open when a cell ends, so a
    cell that also calls `display` renders it twice. Closing it here leaves the
    explicit `display` as the only thing that draws it.
    """
    fig.tight_layout()
    plt.close(fig)
    return fig


def _endpoint(ax, series, colour, dy=-3):
    """Mark the last day, with its value: the number the eye goes looking for."""
    day, value = len(series) - 1, series[-1]
    ax.plot([day], [value], "o", color=colour, markersize=5, zorder=6)
    ax.annotate(f"{value:.3f}", (day, value), xytext=(7, dy),
                textcoords="offset points", fontsize=9, color=colour,
                weight="bold", va="center")


def quality(data, which, title):
    """Daily F1 for the strategies named in `which`."""
    fig, ax = plt.subplots(figsize=(8.4, 3.6))
    # Two policies can end the window a thousandth apart -- which is the point
    # of the chart -- and then their two end labels are written on top of each
    # other. Anything closer than a twentieth gets moved apart by hand.
    ends = sorted(((data["strategies"][n]["f1"][-1], n) for n in which),
                  reverse=True)
    nudge, last = {}, None
    for i, (value, name) in enumerate(ends):
        crowded = last is not None and last - value < .05
        nudge[name] = (-9 if i == 0 else 10) if crowded else -3
        last = value
    for name in which:
        s = data["strategies"][name]
        # `never` goes on top and dashed. Until the day of its one rebuild it is
        # the same run as `once`, so drawn solid and underneath it disappears --
        # and that two curves coincide for 29 days is the thing to see.
        ax.plot(s["f1"], color=COLOUR[name], linewidth=2.2, label=s["label"],
                linestyle="--" if name == "norebuild" and len(which) > 1 else "-",
                zorder=5 if name == "norebuild" else 3)
        _endpoint(ax, s["f1"], COLOUR[name], dy=nudge[name])
        if len(s["rebuild_days"]) == 1:
            day = s["rebuild_days"][0]
            ax.axvline(day, color=COLOUR[name], linestyle=":", linewidth=1.2,
                       zorder=1)
            ax.annotate("rebuilt", (day - .6, .06), ha="right", fontsize=9,
                        color=COLOUR[name])
    _frame(ax, title)
    ax.set_xlim(-.5, len(data["strategies"][which[0]]["f1"]) + 2.5)
    ax.legend(frameon=False, loc="lower left", labelcolor="linecolor")
    return _done(fig)


def split(data, name, title):
    """Precision and recall of one strategy, and the gap between them.

    Drawn together because the whole point is that they move differently: an F1
    curve alone cannot say whether a graph is getting dirty or coming apart.
    """
    s = data["strategies"][name]
    days = range(len(s["f1"]))
    fig, ax = plt.subplots(figsize=(8.4, 3.6))
    ax.fill_between(days, s["recall"], s["precision"], color=NEVER, alpha=.10,
                    linewidth=0)
    ax.plot(days, s["precision"], color="#5C6B73", linewidth=2.2, label="precision")
    ax.plot(days, s["recall"], color=NEVER, linewidth=2.2, label="recall")
    _endpoint(ax, s["precision"], "#5C6B73")
    _endpoint(ax, s["recall"], NEVER)
    _frame(ax, title, ylabel="")
    ax.set_xlim(-.5, len(s["f1"]) + 2.5)
    ax.legend(frameon=False, loc="lower left", labelcolor="linecolor")
    return _done(fig)


def auc_vs_final(data, *, bars=("norebuild", "day29", "daily"),
                 curves=("day29", "daily")):
    """The two scalars side by side, and where the second one comes from.

    Left: what each policy scores on the last day against what it averaged over
    the window. Right: the average *is* the shaded area divided by the days, so
    the two policies that tie on the last day are drawn with theirs filled in.

    One figure rather than two because the claim is a comparison between the
    panels: the bars say the two numbers disagree, the curves say why.
    """
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(11.4, 3.9), gridspec_kw={"width_ratios": [1, 1.25]})

    labels = [data["strategies"][n]["label"].replace(", on", "\non") for n in bars]
    final = [data["strategies"][n]["final_f1"] for n in bars]
    auc = [data["strategies"][n]["auc_f1"] for n in bars]
    x = range(len(bars))
    left.bar([i - .19 for i in x], final, .36, color="#C7D2DC")
    left.bar([i + .19 for i in x], auc, .36, color=[COLOUR[n] for n in bars])
    for i, (f, a) in enumerate(zip(final, auc)):
        left.annotate(f"{f:.3f}", (i - .19, f + .02), ha="center", fontsize=8.5,
                      color="#5C6B73")
        left.annotate(f"{a:.3f}", (i + .19, a + .02), ha="center", fontsize=8.5,
                      weight="bold", color=COLOUR[bars[i]])
    _frame(left, "On the last day, and over the whole month")
    # Extra room above, so the key fits between title and bars. Set with the
    # string and not with get_title(): with loc="left" the title lives in a
    # separate object, get_title() reads the empty centre one, and feeding that
    # back erases the title instead of moving it.
    left.set_title("On the last day, and over the whole month", fontsize=11,
                   loc="left", pad=26, color=INK)
    left.set_xlabel("")
    left.set_xticks(list(x), labels, fontsize=8.5)
    # The key is written under the title rather than in a legend box: a box here
    # sits either on the title or on the tallest pair of bars.
    left.annotate("grey: the last day     colour: the average of all thirty",
                  (0, 1.04), xycoords="axes fraction", fontsize=8.5,
                  color="#5C6B73")

    for name in curves:
        s_ = data["strategies"][name]
        days = range(len(s_["f1"]))
        colour = COLOUR[name]
        right.fill_between(days, s_["f1"], color=colour, alpha=.13, linewidth=0)
        right.plot(days, s_["f1"], color=colour, linewidth=2.2, label=s_["label"])
        right.axhline(s_["auc_f1"], color=colour, linestyle="--", linewidth=1.3)
        # Above its own line, not centred on it: centred, the dashed rule is
        # drawn straight through the digits.
        right.annotate(f"{s_['auc_f1']:.3f}", (len(s_["f1"]) + .8, s_["auc_f1"]),
                       xytext=(0, 4), textcoords="offset points",
                       fontsize=9, color=colour, weight="bold", va="bottom")
    _frame(right, "The average is that shaded area, divided by the days")
    right.set_xlim(-.5, len(data["strategies"][curves[0]]["f1"]) + 4)
    right.legend(frameon=False, loc="lower left", labelcolor="linecolor",
                 fontsize=9)
    return _done(fig)


def area(data, names, title):
    """Why the average over the window is a different question from the last day.

    The shaded region *is* AUC-F1: the dashed line is the height a flat curve
    would need to cover the same area. Two panels rather than one, because the
    quantity being compared is an area and two of them overlaid cannot be.
    """
    fig, axes = plt.subplots(1, len(names), figsize=(8.6, 3.4), sharey=True)
    for ax, name in zip(axes, names):
        s = data["strategies"][name]
        days = range(len(s["f1"]))
        colour = COLOUR[name]
        ax.fill_between(days, s["f1"], color=colour, alpha=.16, linewidth=0)
        ax.plot(days, s["f1"], color=colour, linewidth=2.2)
        ax.axhline(s["auc_f1"], color=colour, linestyle="--", linewidth=1.4)
        # Under the mean line, not above it: above, it crosses the curve in the
        # panel that declines and sits on the curve in the panel that does not.
        ax.annotate(f"average of all 30 days: {s['auc_f1']:.3f}",
                    (.5, s["auc_f1"]), xytext=(0, -7), textcoords="offset points",
                    fontsize=9, color=colour, weight="bold", va="top")
        _endpoint(ax, s["f1"], colour, dy=9)
        _frame(ax, s["label"], ylabel="F1" if ax is axes[0] else "")
        ax.set_xlim(-.5, len(s["f1"]) + 4)
    fig.suptitle(title, x=0.012, ha="left", fontsize=11.5, y=1.02, color=INK)
    return _done(fig)


def sustained(data, title):
    """Last-day F1 against the average of all thirty days, per strategy."""
    names = ["norebuild", "day29", "daily"]
    labels = [data["strategies"][n]["label"] for n in names]
    final = [data["strategies"][n]["final_f1"] for n in names]
    auc = [data["strategies"][n]["auc_f1"] for n in names]
    x = range(len(names))
    fig, ax = plt.subplots(figsize=(8.4, 3.8))
    ax.bar([i - .19 for i in x], final, .36, color="#C7D2DC")
    # One colour per strategy on the second series, so the bars match the lines
    # of the charts above. The legend therefore uses neutral patches: a swatch
    # in one of the three would read as if that series were only that strategy.
    ax.bar([i + .19 for i in x], auc, .36, color=[COLOUR[n] for n in names])
    for i, (f, a) in enumerate(zip(final, auc)):
        ax.annotate(f"{f:.3f}", (i - .19, f + .02), ha="center", fontsize=9,
                    color="#5C6B73")
        ax.annotate(f"{a:.3f}", (i + .19, a + .02), ha="center", fontsize=9,
                    weight="bold", color=COLOUR[names[i]])
    _frame(ax, title)
    ax.set_xlabel("")
    ax.set_xticks(list(x), labels)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color="#C7D2DC", label="F1 on the last day"),
                       Patch(color="#5C6B73", label="F1 averaged over all 30 days")],
              frameon=False, ncol=2, loc="lower left", bbox_to_anchor=(0, 1.02))
    return _done(fig)


def cost(data, title):
    """Where the time goes when 372,585 records are resolved into persons.

    Linear, not logarithmic. A log axis would make the four steps comparable to
    look at, and they are not comparable: one of them is the whole cost and the
    chart should say so at a glance. The shares are annotated so the small ones
    can still be read.
    """
    rows = data["steps"]
    total = sum(r["seconds"] for r in rows)
    fig, ax = plt.subplots(figsize=(8.8, .62 * len(rows) + 1.3))
    LOAD, RESOLVE = "#C7D2DC", "#36617F"
    for i, r in enumerate(rows):
        ax.barh(i, r["seconds"], .6,
                color=LOAD if r["kind"] == "load" else RESOLVE)
        ax.annotate(f"{r['seconds']} s   {r['seconds'] / total:.0%}",
                    (r["seconds"] + total * .015, i), va="center", fontsize=9.5,
                    weight="bold" if r["seconds"] > total / 2 else "normal",
                    color=INK if r["seconds"] > total / 2 else "#5C6B73")
        ax.annotate(r["what"], (total * .015, i + .34), fontsize=8.5,
                    color="#5C6B73", va="top")
    ax.set_yticks(list(range(len(rows))), [r["step"] for r in rows], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlim(0, total * 1.18)
    ax.set_xlabel("seconds")
    ax.set_title(title, fontsize=11, loc="left", pad=12, color=INK)
    ax.grid(axis="y", visible=False)
    ax.tick_params(length=0, colors="#5C6B73")
    return _done(fig)


def spread(groups, title):
    """How wide the similarity scores are, by what the employer field said.

    Bands and not a histogram: 60% of the edges score exactly 1.0, so a
    histogram is one tower and three crumbs. A band per group shows the one
    thing that matters here, which is width.
    """
    fig, ax = plt.subplots(figsize=(8.8, .74 * len(groups) + 1.6))
    NARROW, WIDE = "#36617F", "#89A9C4"
    for i, g in enumerate(groups):
        wide = g["std"] > .05
        colour = WIDE if wide else NARROW
        ax.plot([g["lo"], g["hi"]], [i, i], color=colour, linewidth=1.4,
                solid_capstyle="butt", alpha=.55)
        for end in ("lo", "hi"):
            ax.plot([g[end]], [i], marker="|", markersize=11,
                    markeredgewidth=1.4, color=colour, alpha=.55)
        # Clipped to the range a score can actually take: mean + std runs past
        # 1.0 for the narrow group, and a band drawn there claims scores that
        # cannot exist.
        left = max(g["lo"], g["mean"] - g["std"])
        right = min(g["hi"], g["mean"] + g["std"])
        ax.barh(i, right - left, .34, left=left, color=colour)
        ax.plot([g["mean"]], [i], marker="D", markersize=5, color="#FFFFFF",
                zorder=5)
        # At a fixed x, not at the end of the band: the three bands end at
        # three different places and the labels then line up with nothing.
        # The number names the bar, and the bar is drawn to be that wide: the
        # reader should be able to see where it comes from rather than take it.
        ax.annotate(f"mean {g['mean']:.3f}   ±{g['std']:.3f}", (1.012, i),
                    va="center",
                    fontsize=9.5, weight="bold" if not wide else "normal",
                    color=INK)
        # The example from each group is drawn in `evidence`, not written here:
        # three lines of text under three bands is a second figure pretending
        # to be a caption.
        ax.annotate(f"{g['edges']:,} edges", (.686, i + .34), fontsize=8.5,
                    color="#5C6B73", va="top")
    ax.set_yticks(list(range(len(groups))), [g["group"] for g in groups],
                  fontsize=9.5)
    ax.invert_yaxis()
    # Room under the last row: the edge count is written below each band and
    # the automatic limit cuts the last one off.
    ax.set_ylim(len(groups) - 1 + .62, -.62)
    ax.set_xlim(.68, 1.46)
    # Ticks stop where the scale does: a similarity cannot exceed 1, and an axis
    # labelled up to 1.4 says it can. The room to the right is for the note.
    ax.set_xticks([.7, .8, .9, 1.0])
    ax.set_xlabel("similarity score of the edge")
    ax.set_title(title, fontsize=11, loc="left", pad=26, color=INK)
    ax.annotate("the bar is how far a typical score of that group sits from the "
                "group's own average — one standard deviation either side of it, "
                "and the number is its half-width",
                (0, 1.03), xycoords="axes fraction", fontsize=8.5, color="#5C6B73")
    ax.grid(axis="y", visible=False)
    ax.tick_params(length=0, colors="#5C6B73")
    # The move the shock would make, drawn between the two rows it moves between.
    if len(groups) == 3:
        ax.annotate("", xy=(1.235, 2), xytext=(1.235, 0),
                    arrowprops=dict(arrowstyle="-|>", color=NEVER, linewidth=1.6))
        ax.annotate("where the edges go\nwhen the employer\nfield stops arriving",
                    (1.252, 1), fontsize=9, color=NEVER, va="center")
    return _done(fig)


# ---------------------------------------------------------------------------
# What a batch reaches. Schematic, and deliberately in the two layers the
# opening figure established: entities are boxes, records are circles. Six
# boxes stand in for 215,393.

NEW_RECORD, TOUCHED_RECORD = "#E8830C", "#F6C98A"
QUIET_RECORD, QUIET_ENTITY, NEW_ENTITY = "#C7D2DC", "#9FB3C8", "#1F4E79"


def _dashed_box(x0, y0, x1, y1, stroke, label, *, fill="#F7F9FB", width=1.2):
    return (f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" '
            f'rx="12" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-dasharray="6 4"/>'
            + (_t(x0 + 11, y0 + 18, label, size=12.5, colour=NOTE, weight=600)
               if label else ""))


def reached(batch, entities_touched, records_to_recompute, entities_total):
    """A batch arriving, and the part of the graph it obliges you to redo."""
    body = [_t(40, 34, "What tomorrow's batch actually reaches",
               size=13, weight=600)]
    # The three greys and oranges carry the whole figure, so they are named
    # rather than inferred.
    for x, colour, text in ((40, NEW_RECORD, "arriving records"),
                            (252, TOUCHED_RECORD, "records that must be read again"),
                            (600, QUIET_RECORD, "records nobody has to look at")):
        body.append(f'<circle cx="{x + 7}" cy="{57}" r="7" fill="{colour}"/>')
        body.append(_t(x + 20, 61, text, size=12.5, colour=NOTE))

    # The batch, waiting outside.
    body.append(_t(96, 110, "tomorrow", size=12.5, anchor="middle", weight=600))
    for k, y in enumerate((140, 182, 224, 266)):
        body.append(_node(96, y, NODE_R, NEW_RECORD, ""))
    body.append(_t(96, 300, f"{batch:,} records", size=12.5, anchor="middle",
                   colour=NOTE))
    body.append(f'<line x1="168" y1="196" x2="222" y2="196" stroke="#9FB3C8" '
                f'stroke-width="1.8"/>'
                f'<path d="M 222 196 L 212 190 L 212 202 z" fill="#9FB3C8"/>')

    # Entities nobody has to look at.
    for x0, x1 in ((252, 392), (408, 548), (564, 704)):
        body.append(_dashed_box(x0, 96, x1, 182, QUIET_ENTITY, ""))
        for k in range(3):
            body.append(_node(x0 + 36 + 34 * k, 143, NODE_R, QUIET_RECORD, ""))
    body.append(_t(252, 206, f"left alone — {entities_total - entities_touched:,} "
                             f"entities, untouched and unread", size=12.5, colour=NOTE))

    # Entities the batch reaches, and the record that joins two of them.
    body.append(_dashed_box(240, 248, 716, 372, NEW_RECORD, "", fill="#FFF8F0",
                            width=1.6))
    body.append(_t(252, 268, "recomputed together", size=12.5, colour="#B5651D",
                   weight=600))
    for x0, x1 in ((264, 420), (536, 700)):
        body.append(_dashed_box(x0, 286, x1, 360, QUIET_ENTITY, ""))
        for k in range(3):
            body.append(_node(x0 + 38 + 34 * k, 325, NODE_R, TOUCHED_RECORD, ""))
    body.append(_line(420, 325, 478, 325, NEW_RECORD, 1.8))
    body.append(_line(478, 325, 536, 325, NEW_RECORD, 1.8))
    body.append(_node(478, 325, NODE_R, NEW_RECORD, ""))
    body.append(_t(478, 398, "one arriving record resembles a record in each:",
                   size=12.5, anchor="middle", colour=NOTE))
    body.append(_t(478, 412, "neither entity can be decided without the other",
                   size=12.5, anchor="middle", colour=NOTE))

    # And one that resembles nothing.
    body.append(_dashed_box(760, 286, 876, 360, NEW_ENTITY, "", width=1.6))
    body.append(_node(818, 325, NODE_R, NEW_RECORD, ""))
    body.append(_t(818, 268, "a new person", size=12.5, anchor="middle",
                   colour=NEW_ENTITY, weight=600))
    body.append(_t(818, 398, "resembles nothing", size=12.5, anchor="middle",
                   colour=NOTE))

    body.append(_t(920, 296, f"{entities_touched} entities of {entities_total:,}",
                   size=12.5, weight=600))
    body.append(_t(920, 314, "have to be taken apart", size=12.5, colour=NOTE))
    body.append(_t(920, 340, f"{records_to_recompute:,} records", size=12.5,
                   weight=600))
    body.append(_t(920, 358, "have to be compared again", size=12.5, colour=NOTE))

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1140 440" '
            f'width="100%" role="img"><rect width="1140" height="440" '
            f'fill="#FFFFFF"/>' + "".join(body) + "</svg>")


def divergence(data, title, *, label="CCER", ymax=None):
    """The same metric on a run that degrades and on one that does not.

    Two lines and not one: on its own a rising curve proves nothing, because
    the metric drifts upward as the graph grows. What the alarm rests on is the
    distance between this curve and the one where nothing happened.
    """
    drifted, control = data["drifted"], data["control"]
    days = list(range(1, len(drifted)))
    fig, ax = plt.subplots(figsize=(8.8, 3.8))
    for day, _ in [(c["day"], None) for c in data["change_points"]]:
        ax.axvspan(day, len(drifted), color="#F6C98A", alpha=.22, linewidth=0)
        ax.axvline(day, color="#E8830C", linestyle="--", linewidth=1.2)
        top = ymax or max(v for v in drifted if v is not None) * 1.25
        ax.annotate("the employer field\nstops arriving", (day + 1.8, top * .72),
                    fontsize=9, color="#B5651D", va="top")
    ax.plot(days, control[1:], color="#9FB3C8", linewidth=2.2)
    ax.plot(days, drifted[1:], color=NEVER, linewidth=2.4)
    # Labelled at the end of each line rather than in a legend box: there are
    # two lines, they end far apart, and a box here lands on the title.
    last = len(drifted) - 1
    ax.annotate("the employer field\ngoes missing", (last + 2, drifted[last]),
                fontsize=9.5, color=NEVER, weight=600, va="center")
    ax.annotate("nothing degrades", (last + 2, control[last]),
                fontsize=9.5, color="#7D93A8", va="center")
    if data["alarms"]:
        first = data["alarms"][0]
        ax.axvline(first, color=NEVER, linewidth=1.6)
        span = (ymax or max(v for v in drifted if v is not None) * 1.25)
        ax.annotate(f"alarm: day {first}", (first + 2.6, drifted[first] + span * .05),
                    fontsize=9.5, color=NEVER, weight="bold")
    _frame(ax, title, ylabel=label, unit_scale=False)
    top = ymax or max(v for v in drifted if v is not None) * 1.25
    lo = min(v for v in drifted[1:] + control[1:] if v is not None)
    ax.set_ylim(min(0, lo - (top - lo) * .1), top)
    ax.locator_params(axis="y", nbins=5)
    ax.set_xlabel("day")
    ax.set_xlim(-2, len(drifted) + 26)
    return _done(fig)


def straddling(left, right, score, counts):
    """One similarity edge with its two ends in two different entities, and the
    counting that turns edges like it into a number.

    Same two layers as the opening figure: a box is an entity, a circle is a
    record. The strip underneath is the arithmetic — which edges are counted
    and which are not — because a ratio nobody can see computed is a ratio
    nobody checks.
    """
    body = [_t(40, 34, "An edge the grouping step cut through", size=13,
               weight=600)]
    ends = {}
    for x0, x1, side, anchor in ((60, 400, left, "end"), (560, 900, right, "start")):
        body.append(_dashed_box(x0, 86, x1, 202, QUIET_ENTITY, ""))
        body.append(_t(x0 + 14, 110, f'resolved as “{side["entity"]}”', size=12.5,
                       colour=NOTE, weight=600))
        body.append(_t(x0 + 14, 126, side["note"], size=12.5, colour=NOTE))
        n = side["records"]
        step = min(58, (x1 - x0 - 84) / max(n - 1, 1))
        base = x0 + 42 if anchor == "end" else x1 - 42 - step * (n - 1)
        for k in range(n):
            cx = base + step * k
            edge_end = (k == n - 1) if anchor == "end" else (k == 0)
            body.append(_node(cx, 170, NODE_R, GREY, ""))
            if edge_end:
                body.append(f'<circle cx="{cx}" cy="170" r="20" fill="none" '
                            f'stroke="{NEW_RECORD}" stroke-width="2"/>')
                ends[anchor] = cx
                body.append(_t(cx, 226, side["record"], size=12.5, anchor="middle",
                               weight=600))
    # Drawn in two pieces with a gap for the score, rather than one piece with
    # the score painted over it: the line really is under the text otherwise.
    mid = (ends["end"] + ends["start"]) / 2
    body.append(_line(ends["end"], 170, mid - 32, 170, NEW_RECORD, 2.2))
    body.append(_line(mid + 32, 170, ends["start"], 170, NEW_RECORD, 2.2))
    body.append(_t(mid, 175, f"{score:.3f}", size=12.5, anchor="middle",
                   weight=600, colour="#B5651D"))
    body.append(_t(mid, 134, "similar", size=12.5, anchor="middle", colour=NOTE))

    # The operation, drawn rather than stated.
    body.append(f'<line x1="40" y1="262" x2="920" y2="262" stroke="#E3E8EE" '
                f'stroke-width="1"/>')
    body.append(_t(40, 290, "Every similarity edge is one of two things",
                   size=12.5, weight=600))
    body.append(_dashed_box(44, 310, 196, 374, QUIET_ENTITY, ""))
    body.append(_node(86, 344, NODE_R, GREY, ""))
    body.append(_node(154, 344, NODE_R, GREY, ""))
    body.append(_line(86, 344, 154, 344, "#9FB3C8", 2))
    body.append(_t(206, 340, "both ends in one entity —", size=12.5, colour=NOTE))
    body.append(_t(206, 354, "not counted", size=12.5, colour=NOTE, weight=600))
    body.append(_dashed_box(380, 310, 452, 374, QUIET_ENTITY, ""))
    body.append(_dashed_box(492, 310, 564, 374, QUIET_ENTITY, ""))
    body.append(_node(416, 344, NODE_R, GREY, ""))
    body.append(_node(528, 344, NODE_R, GREY, ""))
    body.append(_line(416, 344, 528, 344, NEW_RECORD, 2))
    body.append(_t(574, 340, "one end in each —", size=12.5, colour=NOTE))
    body.append(_t(574, 354, "counted", size=12.5, colour="#B5651D", weight=600))

    body.append(_t(748, 330, f'{counts["straddling"]:,}', size=12.5,
                   anchor="middle", weight=600, colour="#B5651D"))
    body.append(f'<line x1="700" y1="340" x2="796" y2="340" stroke="{INK}" '
                f'stroke-width="1.2"/>')
    body.append(_t(748, 362, f'{counts["edges"]:,}', size=12.5, anchor="middle",
                   weight=600))
    body.append(_t(812, 348, f'= {counts["ccer_percent"]}%', size=14, weight=600))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 396" '
            f'width="100%" role="img"><rect width="960" height="396" '
            f'fill="#FFFFFF"/>' + "".join(body) + "</svg>")


def after_rebuild(data, title):
    """The signal, and what the rebuilds it ordered did to it.

    One panel, because the question is about one line: a rebuild recomputes the
    whole graph from every record, so if the signal came back down afterwards
    the graph was the problem. The shaded stretches are the ones where the
    arriving data is degraded; the gap between them is where it is clean again.
    """
    ews, rebuilds = data["ews"], data["rebuilds"]
    days = list(range(1, len(ews)))
    bands, start = [], None
    for c in data["change_points"]:
        if c["kind"] == "recovery":
            bands.append((start, c["day"])); start = None
        else:
            start = c["day"]
    if start is not None:
        bands.append((start, len(ews) - 1))

    fig, ax = plt.subplots(figsize=(8.8, 4.0))
    for a, b in bands:
        ax.axvspan(a, b, color="#F6C98A", alpha=.28, linewidth=0)
    for k, day in enumerate(rebuilds):
        ax.axvline(day, color="#2E7D32", linewidth=1.3, alpha=.85, zorder=1)
    ax.plot(days, ews[1:], color="#36617F", linewidth=2.4, zorder=3)
    _frame(ax, title, ylabel="EWS", unit_scale=False)
    ax.set_title(title, fontsize=11, loc="left", pad=30, color=INK)
    lo, hi = min(v for v in ews[1:] if v), max(v for v in ews[1:] if v)
    ax.set_ylim(lo - (hi - lo) * .22, hi + (hi - lo) * .30)
    ax.locator_params(axis="y", nbins=5)
    ax.set_xlabel("day")
    ax.set_xlim(-2, len(ews) + 1)
    mid = (bands[0][1] + bands[1][0]) / 2 if len(bands) > 1 else 45
    ax.annotate("the incoming data is clean again\nand no rebuild runs here",
                (mid, lo - (hi - lo) * .05), ha="center", fontsize=9.5,
                color="#2E7D32", weight=600)
    ax.annotate(f"green: the {len(rebuilds)} rebuilds the detector ordered     "
                f"shaded: the data arriving is degraded",
                (0, 1.03), xycoords="axes fraction", fontsize=9, color="#5C6B73")
    return _done(fig)


def two_signals(data, title):
    """The two graph measurements over one run, with the rebuilds on both.

    Stacked and sharing the day axis so a rebuild lines up across them: the
    whole reading is what the same vertical line does to each panel. One comes
    back to zero every time, the other never does, and neither fact is visible
    in the other panel.
    """
    ccer, ews, rebuilds = data["ccer"], data["ews"], data["rebuilds"]
    days = list(range(1, len(ccer)))
    bands, start = [], None
    for c in data["change_points"]:
        if c["kind"] == "recovery":
            bands.append((start, c["day"])); start = None
        else:
            start = c["day"]
    if start is not None:
        bands.append((start, len(ccer) - 1))

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(8.8, 5.6), sharex=True)
    for ax, series, label in ((top, ccer, "CCER"), (bottom, ews, "EWS")):
        for a, b in bands:
            ax.axvspan(a, b, color="#F6C98A", alpha=.28, linewidth=0)
        for day in rebuilds:
            ax.axvline(day, color="#2E7D32", linewidth=1.3, alpha=.85, zorder=1)
        ax.plot(days, series[1:], color="#36617F", linewidth=2.2, zorder=3)
        ax.set_ylabel(label)
        lo = min(v for v in series[1:] if v is not None)
        hi = max(v for v in series[1:] if v is not None)
        ax.set_ylim(lo - (hi - lo) * .18, hi + (hi - lo) * .22)
        ax.locator_params(axis="y", nbins=4)
        ax.grid(axis="x", visible=False)
        ax.tick_params(length=0, colors="#5C6B73")
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
    top.set_title(title, fontsize=11, loc="left", pad=30, color=INK)
    top.annotate(f"green: the {len(rebuilds)} rebuilds the detector ordered     "
                 f"shaded: the arriving records are degraded",
                 (0, 1.06), xycoords="axes fraction", fontsize=9, color="#5C6B73")
    top.annotate("back to zero after every one", (62, max(v for v in ccer[1:] if v) * .92),
                 fontsize=9.5, color="#2E7D32", weight=600)
    bottom.annotate("never comes back down", (62, min(v for v in ews[1:] if v) +
                    (max(v for v in ews[1:] if v) - min(v for v in ews[1:] if v)) * .08),
                    fontsize=9.5, color=NEVER, weight=600)
    bottom.set_xlabel("day")
    bottom.set_xlim(-2, len(ccer) + 1)
    return _done(fig)


def evidence(groups, title):
    """One real edge from each of the three populations, drawn.

    The bands say the three groups have different widths; these say why. Drawn
    rather than listed because the thing being compared is a pair of records
    and the one piece of evidence that does or does not corroborate the names.
    """
    body = [_t(40, 34, title, size=13, weight=600)]
    tone = {0: "#2E7D32", 1: "#B5651D", 2: NEVER}
    for i, g in enumerate(groups):
        e = g.get("example")
        if not e:
            continue
        y = 96 + i * 86
        body.append(_t(40, y - 18, g["group"], size=12.5, weight=600, colour=NOTE))
        body.append(_node(96, y + 10, NODE_R, GREY, ""))
        body.append(_node(344, y + 10, NODE_R, GREY, ""))
        body.append(_line(112, y + 10, 196, y + 10, "#9FB3C8", 2))
        body.append(_line(264, y + 10, 328, y + 10, "#9FB3C8", 2))
        body.append(_t(230, y + 15, f'{e["score"]:.3f}', size=12.5, anchor="middle",
                       weight=600, colour=tone[i]))
        body.append(_t(96, y + 44, e["a"], size=12.5, anchor="middle"))
        body.append(_t(344, y + 44, e["b"], size=12.5, anchor="middle"))
        body.append(_t(420, y + 6, e["why"], size=12.5, colour=INK))
        body.append(_t(420, y + 24, f'and across the {g["edges"]:,} edges like it, '
                                    f'the scores spread by {g["std"]:.3f}',
                       size=12.5, colour=NOTE))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 {96 + 86 * len(groups)}" '
            f'width="100%" role="img"><rect width="980" height="{96 + 86 * len(groups)}" '
            f'fill="#FFFFFF"/>' + "".join(body) + "</svg>")




def _company(x, y, label):
    """A company, drawn as a square. Records are circles everywhere in this
    notebook; without a different shape a company node reads as one more
    record, and the whole point of the figure is that they are two layers."""
    side = NODE_R * 1.8
    return (f'<rect x="{x - side / 2:.0f}" y="{y - side / 2:.0f}" '
            f'width="{side:.0f}" height="{side:.0f}" rx="4" fill="#8FA7BC"/>'
            + _t(x, y + side / 2 + 20, label, size=12.5, anchor="middle",
                 colour=NOTE, mono=True))


def cascade(title):
    """When one person becomes four, the companies have to be dealt out again.

    Two halves over the same three companies, drawn in the same places so the
    eye can see which edge moved. The point is not that the person split -- the
    figures above have said that -- but that nothing hanging off the person
    survives the split untouched.
    """
    ORGS = {"COPRODELI USA": 240, "IRON MOUNTAIN INDUSTRIES": 580,
            "APRILIA WORLD SERVICE": 900}
    BRIDGE = "Thomas Mcdonald"
    PEOPLE = {"j": ("Thomas J Mcdonald",), "h": ("Thomas H Mcdonald",),
              "bridge": (BRIDGE,), "g": ("Thomas G Mcdonald",)}

    def half(y0, boxes, wiring, caption):
        out = [_t(40, y0 - 16, caption, size=13, weight=600)]
        anchors = {}
        for (x0, x1, who) in boxes:
            out.append(_dashed_box(x0, y0, x1, y0 + 96, QUIET_ENTITY, "Person"))
            names = sum((PEOPLE[k] for k in who), ())
            step = (x1 - x0) / (len(names) + 1)
            for k, name in enumerate(names):
                cx = x0 + step * (k + 1)
                out.append(_node(cx, y0 + 46, NODE_R,
                                 NEW_RECORD if name == BRIDGE else GREY, ""))
                out.append(_t(cx, y0 + 80, name, size=12.5, anchor="middle",
                              colour=INK if name == BRIDGE else NOTE))
            for k in who:
                anchors[k] = (x0 + x1) / 2
        for who, org in wiring:
            out.append(_line(anchors[who], y0 + 96, ORGS[org], y0 + 182,
                             "#9FB3C8", 1.6))
        for org, x in ORGS.items():
            out.append(_company(x, y0 + 182, org))
        return out

    wiring_before = [("bridge", o) for o in ORGS]
    wiring_after = [("bridge", "COPRODELI USA"),
                    ("h", "IRON MOUNTAIN INDUSTRIES"),
                    ("g", "APRILIA WORLD SERVICE")]
    body = [_t(40, 36, title, size=15, weight=600)]
    body += half(80, [(60, 1010, ("j", "h", "bridge", "g"))], wiring_before,
                 "today — one person, and the three companies it files for")
    body += half(400, [(60, 280, ("j",)), (300, 520, ("h",)),
                       (540, 760, ("bridge",)), (780, 1010, ("g",))],
                 wiring_after,
                 "take out the middle record — four persons, and the companies "
                 "dealt out again")
    body.append(_t(40, 690, "Nothing about the companies changed. Which person "
                            "each of them belongs to did — and Thomas J is "
                            "left with none.", size=12.5, colour=NOTE))
    body.append(_t(40, 710, "A recomputation that stops at the person layer "
                            "leaves these three edges pointing at an entity "
                            "that no longer exists.", size=12.5, colour=NOTE))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 730" '
            f'width="100%" role="img"><rect width="1060" height="730" '
            f'fill="#FFFFFF"/>' + "".join(body) + "</svg>")
