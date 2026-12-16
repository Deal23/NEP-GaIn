"""Regenerate the melting overview and functional-summary.csv from benchmarks.csv."""

import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import median

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


HERE = Path(__file__).resolve().parent
FIGURES = HERE / "figures"
SYSTEMS = ("Ga", "In", "EGaIn")
FAMILIES = {"LDA": ("o", "#00786E"), "PBE": ("s", "#536B93"), "PBE+D3": ("^", "#B65424")}
METRICS = ("tm_error_pct", "density_error_pct", "rdf_peak_error_pct", "diffusion_error_pct")
INK, MUTED = "#19354A", "#485E6B"


def load_groups():
    with (HERE / "benchmarks.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    by_id = {(r["system"], r["paper_model"]): r for r in rows}
    expected = {(s, f"{family}({i})") for s in SYSTEMS for family in FAMILIES for i in range(1, 7)}
    if by_id.keys() != expected or len(rows) != len(expected):
        raise ValueError("Expected one row for each material, functional and loss-weight setting")
    return {(s, family): [by_id[s, f"{family}({i})"] for i in range(1, 7)]
            for s in SYSTEMS for family in FAMILIES}


def write_summary(groups):
    with (HERE / "functional-summary.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["system", "functional", "n_models", *(f"median_{m}" for m in METRICS)])
        for (system, family), rows in groups.items():
            medians = [median(Decimal(r[m]) for r in rows) for m in METRICS]
            writer.writerow([system, family, len(rows), *(v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) for v in medians)])


def residual(row):
    return float(row["tm_K"]) - float(row["tm_ref_K"])


def plot(groups):
    fig = plt.figure(figsize=(10.4, 3.9), facecolor="white")
    for x, kicker, title in [(0.025, "01  /  PHASE IDENTIFICATION", "Prepared EGaIn interface"),
                             (0.403, "02  /  MELTING BENCHMARK", "Melting across 18 potentials")]:
        fig.text(x, 0.925, kicker, weight="bold", fontsize=8.5, color="#00786E")
        fig.text(x, 0.835, title, weight="bold", fontsize=16, color=INK)
    fig.add_artist(Line2D([0.375, 0.375], [0.10, 0.94], transform=fig.transFigure, color="#DCE4E8"))

    # Spatial map from the left half of Fig. 8b; retain the original L_i color bar.
    panel = plt.imread(FIGURES / "fig8b-lindemann.png")
    image = fig.add_axes([0.026, 0.175, 0.314, 0.615])
    image.imshow(panel[64:362, 2:405])
    image.set_axis_off()
    fig.text(0.025, 0.117, "Low $L_i$: solid-like     High $L_i$: liquid-like", fontsize=10, color=INK)
    fig.text(0.025, 0.049, "Fig. 8b · Hua & Liu (2026) · CC BY 4.0", fontsize=8, color=MUTED)

    ax = fig.add_axes([0.478, 0.211, 0.377, 0.486])
    ax.axvline(0, color=INK, lw=1.1, linestyle=(0, (3, 3)), zorder=1)
    for separator in (0.5, 1.5):
        ax.axhline(separator, color="#DFE7EA", lw=0.8, zorder=0)
    for y, system in zip((2, 1, 0), SYSTEMS):
        for band, (family, (marker, color)) in zip((0.22, 0, -0.22), FAMILIES.items()):
            group = groups[system, family]
            # Stagger the six paper indices vertically; only the horizontal axis is quantitative.
            ax.scatter([residual(r) for r in group], [y + band + (i - 2.5) * 0.034 for i in range(6)],
                       s=35, marker=marker, facecolor=color, edgecolor="white", linewidth=0.55, zorder=3)
        best = min((r for family in FAMILIES for r in groups[system, family]), key=lambda r: abs(residual(r)))
        ax.text(1.04, y + 0.08, f"{residual(best):+.2f} K".replace("-", "−"),
                transform=ax.get_yaxis_transform(), va="center", color=INK, fontsize=11, weight="bold")
        ax.text(1.04, y - 0.22, best["paper_model"], transform=ax.get_yaxis_transform(),
                va="center", color=MUTED, fontsize=8.5)
    ax.text(1.04, 1.035, "Closest of 18", transform=ax.transAxes, color=MUTED, fontsize=8.5)
    ax.set(xlim=(-200, 32), ylim=(-0.46, 2.46), xticks=[-200, -150, -100, -50, 0],
           yticks=[2, 1, 0], yticklabels=SYSTEMS)
    ax.tick_params(axis="y", length=0, pad=6, labelsize=11, colors=INK)
    ax.tick_params(axis="x", length=3, labelsize=9, colors=MUTED)
    ax.spines[["right", "top", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#9BABB5")
    ax.set_xlabel("Simulated − experimental melting point (K)", color=INK, fontsize=10, labelpad=5)
    handles = [Line2D([], [], marker=m, color=c, linestyle="none", markersize=6, label=f)
               for f, (m, c) in FAMILIES.items()]
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(0.397, 0.765),
               frameon=False, ncol=3, columnspacing=1.0, handletextpad=0.05, fontsize=9.5)
    fig.savefig(FIGURES / "overview.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    groups = load_groups()
    write_summary(groups)
    plot(groups)
