"""Plot the archived Table 2 schedule totals as SVG and PNG (requires Matplotlib)."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import StrMethodFormatter


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (
    ROOT / "results/raw/local-table2-local-comparison-20261118/summary_by_case.csv"
)
OUTPUT = ROOT / "results/figures/table2-schedules"
THREADS = (3, 4, 5, 10)
METHODS = {
    "period": ("PERIOD", "#15616D", "o", "-"),
    "serial": ("Serial candidate", "#A84325", "s", "--"),
}
BUDGET = 10_000
LABEL_PLACEMENT = {
    ("period", 3): ((-8, -4), "right"),
    ("serial", 5): ((9, -12), "left"),
}


def main():
    with SOURCE.open(encoding="utf-8", newline="") as source:
        rows = {(row["method"], row["case"]): row for row in csv.DictReader(source)}

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "text.color": "#202A35",
            "axes.labelcolor": "#202A35",
            "svg.hashsalt": "cs340-period-table2",
        }
    )
    figure, axis = plt.subplots(figsize=(8.6, 5.0))
    figure.subplots_adjust(left=0.14, right=0.94, bottom=0.23, top=0.76)
    figure.text(
        0.14, 0.94, "Total schedules by thread count",
        fontsize=19, fontweight="bold", va="top",
    )
    figure.text(0.14, 0.865, "Table 2 · SCTBench reorder series", color="#526074")
    axis.set_yscale("log")
    axis.set_ylim(10, 23_000)
    axis.set_xlim(2.55, 10.65)
    axis.set_xticks(THREADS)
    axis.set_yticks((20, 100, 500, 2_000, 10_000))
    axis.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axis.minorticks_off()
    axis.grid(axis="y", color="#DCE3EB", linewidth=0.8)
    axis.set_axisbelow(True)
    axis.spines[["top", "right", "left"]].set_visible(False)
    axis.spines["bottom"].set_color("#BAC5D2")
    axis.tick_params(length=0, pad=7, colors="#526074")
    axis.set_xlabel("Threads", labelpad=8)
    axis.set_ylabel("Schedules explored (log scale)", labelpad=10)
    axis.axhline(BUDGET, color="#798595", linestyle=":", linewidth=1.2)

    legend_handles = []
    for method, (label, color, marker, style) in METHODS.items():
        settings = [rows[method, f"reorder_{threads}"] for threads in THREADS]
        means = [float(row["mean_schedules"]) for row in settings]
        deviations = [float(row["sd_schedules"]) for row in settings]
        axis.plot(THREADS, means, color=color, linestyle=style, linewidth=1.8)
        legend_handles.append(
            Line2D([], [], color=color, marker=marker, linestyle=style, label=label)
        )

        for threads, row, mean, deviation in zip(THREADS, settings, means, deviations):
            no_detection = int(row["not_found"]) == int(row["search_valid"])
            axis.errorbar(
                threads, mean, yerr=deviation, fmt=marker, color=color,
                markerfacecolor="white" if no_detection else color,
                markeredgewidth=1.6, markersize=5, capsize=3, zorder=3,
            )
            if no_detection:
                offset, alignment = (-9, 9), "right"
                annotation = f"{mean:,.0f} · no detection ({row['not_found']}/{row['search_valid']})"
            else:
                offset = (0, -16) if method == "period" else (0, 9)
                offset, alignment = LABEL_PLACEMENT.get(
                    (method, threads), (offset, "center")
                )
                annotation = f"{mean:,.0f}"
            axis.annotate(
                annotation, (threads, mean), xytext=offset, textcoords="offset points",
                color=color, fontsize=10, ha=alignment, va="bottom",
            )

    legend_handles.append(
        Line2D([], [], color="#798595", linestyle=":", label="10,000-schedule budget")
    )
    figure.legend(
        handles=legend_handles, loc="upper left", bbox_to_anchor=(0.14, 0.825),
        borderaxespad=0, frameon=False, ncol=3, fontsize=10,
    )
    figure.text(
        0.14, 0.082,
        "Mean of 3 attempts per setting. Sample SD was 0 for every total.",
        fontsize=9, color="#526074",
    )
    figure.text(
        0.14, 0.049, "Source: archived Table 2 batch summary (summary_by_case.csv).",
        fontsize=9, color="#526074",
    )
    svg = OUTPUT.with_suffix(".svg")
    figure.savefig(svg, metadata={"Date": None})
    lines = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("\n".join(line.rstrip() for line in lines) + "\n",
                   encoding="utf-8", newline="\n")
    figure.savefig(OUTPUT.with_suffix(".png"), dpi=220)
    plt.close(figure)


if __name__ == "__main__":
    main()
