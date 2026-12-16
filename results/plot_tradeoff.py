"""Regenerate the README figure from benchmarks.csv (Python 3 + matplotlib)."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt


HERE = Path(__file__).resolve().parent
STYLES = {"LDA": ("o", "#00786E"), "PBE": ("s", "#596E95"), "PBE+D3": ("^", "#BA521F")}


def main():
    with (HERE / "benchmarks.csv").open(encoding="utf-8", newline="") as file:
        rows = [r for r in csv.DictReader(file) if r["system"] == "EGaIn"]
    ref, = {float(r["tm_ref_K"]) for r in rows}

    fig, ax = plt.subplots(figsize=(8.4, 3.8), facecolor="white")
    fig.subplots_adjust(left=0.10, right=0.98, top=0.83, bottom=0.16)
    fig.text(0.10, 0.91, "Melting and density in eutectic Ga–In", size=14, weight="bold", color="#19354A")
    for family, (marker, color) in STYLES.items():
        group = [r for r in rows if r["paper_model"].split("(")[0] == family]
        ax.scatter([float(r["density_error_pct"]) for r in group], [float(r["tm_K"]) for r in group],
                   label=family, marker=marker, s=58, color=color, edgecolors="white", linewidths=0.8, zorder=3)
    fig.legend(loc="upper right", bbox_to_anchor=(0.99, 0.986), ncol=3, frameon=False,
               fontsize=9, columnspacing=0.9, handletextpad=0.15)

    ax.axhline(ref, linestyle=(0, (4, 3)), linewidth=1.1, color="#526575")
    ax.annotate(f"Experiment: {ref:g} K", xy=(0.0, ref), xytext=(0, 5), textcoords="offset points",
                size=9, color="#344A5C")
    # Label the lowest-error model for each property.
    for metric, offset in [("tm_error_pct", (-8, -14)), ("density_error_pct", (10, 5))]:
        r = min(rows, key=lambda row: float(row[metric]))
        ax.annotate(r["paper_model"], (float(r["density_error_pct"]), float(r["tm_K"])),
                    xytext=offset, textcoords="offset points", ha="right" if offset[0] < 0 else "left",
                    size=9, weight="bold", color=STYLES[r["paper_model"].split("(")[0]][1])

    ax.set(xlabel="Mean absolute percentage error in density (%)", ylabel="Melting temperature (K)",
           xlim=(-0.15, 7.0), ylim=(90, 313), yticks=[100, 150, 200, 250, 300])
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#AEBBC2")
    ax.tick_params(colors="#415463", labelsize=9, length=3)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#E2E8EC", linewidth=0.7)
    fig.savefig(HERE / "egain-tradeoff.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
