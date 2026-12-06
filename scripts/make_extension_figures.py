"""Plot archived depth-limit extension results as SVG and PNG (requires Matplotlib)."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results/processed/extension-summary.csv"
OUT_DIR = ROOT / "results/figures"
DEPTHS = (1, 2, 3, 4, 5)
CASES = (
    ("CVE-2016-7911", "#15616D", "o", "-"),
    ("CVE-2016-9806", "#D97706", "s", "--"),
    ("CVE-2017-15265", "#A84325", "^", "-"),
)


def load_summary():
    rows = {}
    with SOURCE.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            rows[(row["case"], int(row["depth"]), row["metric"])] = (
                float(row["mean"]) if row["mean"] else None,
                float(row["sample_sd"]) if row["sample_sd"] else 0.0,
            )
    return rows


def setup_rc(hashsalt):
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "text.color": "#202A35",
            "axes.labelcolor": "#202A35",
            "svg.hashsalt": hashsalt,
        }
    )


def save_outputs(figure, stem):
    svg = OUT_DIR / f"{stem}.svg"
    png = OUT_DIR / f"{stem}.png"
    figure.savefig(svg, metadata={"Date": None})
    lines = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text(
        "\n".join(line.rstrip() for line in lines) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    figure.savefig(png, dpi=220)
    plt.close(figure)


def plot_schedules(rows):
    setup_rc("cs340-period-ext-schedules")
    figure, axis = plt.subplots(figsize=(8.6, 5.1))
    figure.subplots_adjust(left=0.12, right=0.92, bottom=0.23, top=0.76)
    figure.text(
        0.12, 0.94, "Total explored schedules by depth limit",
        fontsize=18, fontweight="bold", va="top",
    )
    figure.text(
        0.12, 0.865, "Extension · PERIOD on three selected CVEs (depths 1–5)",
        color="#526074",
    )

    axis.set_xlim(0.72, 5.45)
    axis.set_ylim(-10, 110)
    axis.set_xticks(DEPTHS)
    axis.set_yticks((0, 20, 40, 60, 80, 100))
    axis.grid(axis="y", color="#DCE3EB", linewidth=0.8)
    axis.set_axisbelow(True)
    axis.spines[["top", "right", "left"]].set_visible(False)
    axis.spines["bottom"].set_color("#BAC5D2")
    axis.tick_params(length=0, pad=7, colors="#526074")
    axis.set_xlabel("Search depth limit (-d)", labelpad=8)
    axis.set_ylabel("Mean schedules explored", labelpad=10)

    legend_handles = []
    for case, color, marker, style in CASES:
        means = [rows[(case, d, "schedules")][0] for d in DEPTHS]
        axis.plot(
            DEPTHS, means, color=color, linestyle=style, linewidth=1.9,
            marker=marker, markersize=5.5, zorder=3,
        )
        legend_handles.append(
            Line2D([], [], color=color, marker=marker, linestyle=style, label=case)
        )

    axis.annotate(
        "all = 2", (1, 2), xytext=(0, 12), textcoords="offset points",
        color="#526074", fontsize=9.5, ha="center", va="bottom",
    )
    placements = {
        ("CVE-2017-15265", 2): ((-8, 9), "right", "bottom"),
        ("CVE-2016-9806", 2): ((14, 4), "left", "center"),
        ("CVE-2016-7911", 2): ((0, -11), "center", "top"),
    }
    for case, color, _, _ in CASES:
        for d in (2, 3, 4, 5):
            val = rows[(case, d, "schedules")][0]
            if d == 5:
                offset, ha, va = (10, 0), "left", "center"
            elif (case, d) in placements:
                offset, ha, va = placements[(case, d)]
            else:
                offset, ha, va = (0, 9), "center", "bottom"
            axis.annotate(
                f"{val:.0f}", (d, val), xytext=offset, textcoords="offset points",
                color=color, fontsize=10, ha=ha, va=va,
            )

    figure.legend(
        handles=legend_handles, loc="upper left", bbox_to_anchor=(0.12, 0.825),
        borderaxespad=0, frameon=False, ncol=3, fontsize=10,
    )
    figure.text(
        0.12, 0.082,
        "Mean of 3 completed runs per setting (2 dry-run aborts retained separately). Sample SD was 0.",
        fontsize=9, color="#526074",
    )
    figure.text(
        0.12, 0.049,
        "Source: results/processed/extension-summary.csv; scripts/make_extension_figures.py.",
        fontsize=9, color="#526074",
    )
    save_outputs(figure, "fig05-depth-schedules")


def plot_errors(rows):
    setup_rc("cs340-period-ext-errors")
    figure, axis = plt.subplots(figsize=(8.6, 5.1))
    figure.subplots_adjust(left=0.12, right=0.89, bottom=0.23, top=0.76)
    figure.text(
        0.12, 0.94, "Observed error schedules by depth limit",
        fontsize=18, fontweight="bold", va="top",
    )
    figure.text(
        0.12, 0.865, "Extension · PERIOD on three selected CVEs (depths 1–5)",
        color="#526074",
    )

    axis.set_xlim(0.72, 5.65)
    axis.set_ylim(-0.95, 9.4)
    axis.set_xticks(DEPTHS)
    axis.set_yticks((0, 2, 4, 6, 8))
    axis.grid(axis="y", color="#DCE3EB", linewidth=0.8)
    axis.set_axisbelow(True)
    axis.spines[["top", "right", "left"]].set_visible(False)
    axis.spines["bottom"].set_color("#BAC5D2")
    axis.tick_params(length=0, pad=7, colors="#526074")
    axis.set_xlabel("Search depth limit (-d)", labelpad=8)
    axis.set_ylabel("Mean error schedules (± sample SD)", labelpad=10)

    legend_handles = []
    for case, color, marker, style in CASES:
        means = [rows[(case, d, "error_count")][0] for d in DEPTHS]
        sds = [rows[(case, d, "error_count")][1] for d in DEPTHS]
        axis.plot(
            DEPTHS, means, color=color, linestyle=style, linewidth=1.9, zorder=2,
        )
        for d, mean, sd in zip(DEPTHS, means, sds):
            axis.errorbar(
                d, mean, yerr=sd if sd > 0 else None, fmt=marker, color=color,
                markersize=5.5, capsize=3.5, elinewidth=1.4, zorder=3,
            )
        legend_handles.append(
            Line2D([], [], color=color, marker=marker, linestyle=style, label=case)
        )

    axis.annotate(
        "all = 0", (1, 0), xytext=(0, 12), textcoords="offset points",
        color="#526074", fontsize=9.5, ha="center", va="bottom",
    )
    axis.annotate(
        "2 (7911, 9806)", (2, 2), xytext=(-10, 9), textcoords="offset points",
        color="#202A35", fontsize=9.5, ha="right", va="bottom",
    )
    val_15265_d2, sd_15265_d2 = rows[("CVE-2017-15265", 2, "error_count")]
    axis.annotate(
        f"{val_15265_d2:.2f} ± {sd_15265_d2:.2f}",
        (2, val_15265_d2 - sd_15265_d2), xytext=(8, -6),
        textcoords="offset points", color="#A84325", fontsize=9.5,
        ha="left", va="top",
    )

    for case, color, _, _ in CASES:
        for d in (3, 4, 5):
            val, sd = rows[(case, d, "error_count")]
            text = f"{val:.2f} ± {sd:.2f}" if sd > 0 else f"{val:.0f}"
            if d == 5:
                offset, ha, va = (10, 0), "left", "center"
            elif case == "CVE-2017-15265":
                offset, ha, va = (0, -14), "center", "top"
            else:
                offset, ha, va = (0, 9), "center", "bottom"
            axis.annotate(
                text, (d, val), xytext=offset, textcoords="offset points",
                color=color, fontsize=9.5 if sd > 0 else 10, ha=ha, va=va,
            )

    figure.legend(
        handles=legend_handles, loc="upper left", bbox_to_anchor=(0.12, 0.825),
        borderaxespad=0, frameon=False, ncol=3, fontsize=10,
    )
    figure.text(
        0.12, 0.082,
        "Mean ± sample SD (n-1) over 3 completed runs. Extra 15265 hits at d=2/d=5 did not replay.",
        fontsize=9, color="#526074",
    )
    figure.text(
        0.12, 0.049,
        "Source: results/processed/extension-summary.csv; scripts/make_extension_figures.py.",
        fontsize=9, color="#526074",
    )
    save_outputs(figure, "fig06-depth-errors")


def main():
    rows = load_summary()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    plot_schedules(rows)
    plot_errors(rows)
    print("Wrote fig05-depth-schedules.{svg,png} and fig06-depth-errors.{svg,png}")


if __name__ == "__main__":
    main()
