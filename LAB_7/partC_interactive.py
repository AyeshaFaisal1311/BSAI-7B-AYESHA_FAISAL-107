"""
Week 7, Task C: brush the route scatter.
    python partC_interactive.py          opens the interactive window
    python partC_interactive.py --png    only saves the default view
Drag a box on the left. Press r or the Reset button to select all again.
"""
import sys
import matplotlib
if "--png" in sys.argv:
    matplotlib.use("Agg")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import vizlib, geolib, dashlib

MODES = ["Metro", "BRT", "Bus", "Ferry"]
COL = dict(zip(MODES, vizlib.PALETTE["series"] + [vizlib.PALETTE["series_4th"]]))
MARK = dict(zip(MODES, ["o", "s", "^", "D"]))
from matplotlib.widgets import Button

vizlib.style_defaults(dpi=100)
r = pd.read_csv("clean/routes.csv").dropna(subset=["punctuality_pct"]).reset_index(drop=True)
total = r.boardings_annual.sum()

fig, (ax, side) = plt.subplots(1, 2, figsize=(12, 6), gridspec_kw={"width_ratios": [1.7, 1]})
fig.subplots_adjust(bottom=0.2, top=0.86, wspace=0.3)
points = {}
for m in MODES:
    g = r[r["mode"] == m]
    points[m] = ax.scatter(g.crowding_index, g.punctuality_pct, color=COL[m], marker=MARK[m], s=55, label=m)
ax.set(xlabel="Crowding index", ylabel="Punctuality (%)")
ax.legend(loc="lower left")
ax.set_xlim(0.45, 1.4); ax.set_ylim(55, 102)
ax.autoscale(False)          # stops the brush box from stretching the axes
fig.suptitle("Compare routes inside one mode: across modes the pattern is misleading", fontweight="bold")
fig.text(0.01, 0.02, "Synthetic data, CDB601220. 33 of 36 routes (3 have no punctuality figure). Each route is counted once.\n"
         "Drag a box to select. r or Reset selects all. A selection shows which routes are there, not why they are late.", fontsize=8)


def repaint(mask):
    for m in MODES:
        sel = mask[r["mode"] == m]
        points[m].set_alpha(None)
        points[m].set_facecolors([matplotlib.colors.to_rgba(COL[m], 1.0 if s else 0.12) for s in sel])
        points[m].set_edgecolors("face")
    chosen = r[mask]
    counts = chosen["mode"].value_counts().reindex(MODES, fill_value=0)
    side.clear()
    side.barh(MODES, counts, color=[COL[m] for m in MODES])
    side.invert_yaxis()
    side.set_xlim(0, r["mode"].value_counts().max() + 3)
    for i, m in enumerate(MODES):
        side.text(counts[m] + 0.3, i, f"{counts[m]} of {(r['mode'] == m).sum()}", va="center")
    side.set_xlabel("Routes selected")
    share = chosen.boardings_annual.sum() / total
    side.set_title(f"{len(chosen)} routes, {share:.0%} of boardings\non these 33 routes", fontsize=10)
    fig.canvas.draw_idle()


brush = dashlib.LinkedBrush(ax, r, "crowding_index", "punctuality_pct", on_select=repaint)
brush.clear()


def reset(event=None):
    if brush.selector is not None:
        brush.selector.clear()
    brush.clear()


button = Button(fig.add_axes([0.88, 0.05, 0.09, 0.05]), "Reset")
button.on_clicked(reset)
fig.canvas.mpl_connect("key_press_event", lambda e: reset() if e.key == "r" else None)

fig.savefig("partC_default.png", dpi=300, bbox_inches="tight")
if "--png" in sys.argv:
    mask = brush.simulate((0.9, 60, 1.4, 80))       # test a drag with no window
    assert 0 < mask.sum() < len(r)
    reset()
    assert brush.mask.all()
    print("brush test passed; saved partC_default.png")
else:
    plt.show()
