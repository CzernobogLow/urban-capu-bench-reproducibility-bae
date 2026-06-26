"""Draw the final four-panel Figure 3 coverage-area figure.

The script uses the reviewer-requested coverage-area plotting tables:

- tables/figure7_cross_strategy_uq_summary.csv
- tables/figure7_sensor_conditional_uq.csv
- tables/figure7_panel_d_sensor_coverage_area_curve.csv

It writes figure3_cross_strategy_uq_coverage_area in PNG, PDF, and TIF format
to figures/main/.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd


PACKAGE_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PACKAGE_ROOT / "tables"
FIGURE_DIR = PACKAGE_ROOT / "figures" / "main"

SUMMARY_CSV = TABLE_DIR / "figure7_cross_strategy_uq_summary.csv"
SENSOR_CSV = TABLE_DIR / "figure7_sensor_conditional_uq.csv"
PANEL_D_CSV = TABLE_DIR / "figure7_panel_d_sensor_coverage_area_curve.csv"
OUT_NAME = "figure3_cross_strategy_uq_coverage_area"

COLORS = {
    "CAPU": "#0072B2",
    "Open / masked Gaussian": "#D55E00",
    "Wind-upwind ray": "#009E73",
    "reported": "#666666",
}

MARKERS = {
    "reported learned region": "X",
    "fold conformal": "o",
    "scenario-cluster conformal": "s",
}


def configure_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Calibri", "DejaVu Sans"],
            "font.size": 8,
            "axes.labelsize": 8,
            "axes.titlesize": 9,
            "xtick.labelsize": 7,
            "ytick.labelsize": 7,
            "legend.fontsize": 7,
            "figure.dpi": 150,
            "savefig.dpi": 300,
            "axes.linewidth": 0.8,
            "xtick.major.width": 0.8,
            "ytick.major.width": 0.8,
        }
    )


def clean_axes(ax: plt.Axes, grid_axis: str = "y") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, axis=grid_axis, color="#E6E6E6", linewidth=0.7)
    ax.set_axisbelow(True)


def label_panel(ax: plt.Axes, label: str) -> None:
    ax.text(
        -0.12,
        1.08,
        label,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=11,
        fontweight="bold",
    )


def estimator_color(estimator: str, policy: str) -> str:
    if policy == "reported learned region":
        return COLORS["reported"]
    return COLORS[estimator]


def plot_coverage_tradeoff(ax: plt.Axes, summary: pd.DataFrame) -> None:
    for _, row in summary.iterrows():
        color = estimator_color(row["estimator"], row["region_policy"])
        ax.scatter(
            row["domain_clipped_area_over_domain"],
            row["coverage"],
            s=78 if row["region_policy"] == "reported learned region" else 58,
            c=color,
            marker=MARKERS[row["region_policy"]],
            edgecolor="black",
            linewidth=0.6,
            zorder=3,
        )
    ax.axhline(0.90, color="#333333", linestyle="--", linewidth=0.9)
    ax.text(0.02, 0.925, "Nominal 90%", fontsize=7, color="#333333")
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.set_xlabel("Domain-clipped area / domain")
    ax.set_ylabel("Empirical source coverage")
    ax.set_title("Coverage-area tradeoff")
    clean_axes(ax)

    capu_reported = summary[
        (summary["estimator"] == "CAPU")
        & (summary["region_policy"] == "reported learned region")
    ].iloc[0]
    ax.annotate(
        "CAPU reported\nlearned region",
        xy=(capu_reported["domain_clipped_area_over_domain"], capu_reported["coverage"]),
        xytext=(0.14, 0.22),
        arrowprops=dict(arrowstyle="-", color="#777777", linewidth=0.6),
        fontsize=7,
        ha="left",
        va="center",
    )

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=COLORS["CAPU"], markeredgecolor="black", label="CAPU"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=COLORS["Open / masked Gaussian"], markeredgecolor="black", label="Open / masked Gaussian"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=COLORS["Wind-upwind ray"], markeredgecolor="black", label="Wind-upwind"),
        Line2D([0], [0], marker="X", color="none", markerfacecolor=COLORS["reported"], markeredgecolor="black", label="reported region"),
        Line2D([0], [0], marker="s", color="none", markerfacecolor="white", markeredgecolor="black", label="scenario-cluster"),
    ]
    ax.legend(handles=handles, frameon=False, loc="lower right", borderaxespad=0.2)


def plot_near_nominal_area(ax: plt.Axes, summary: pd.DataFrame) -> None:
    selected = summary[summary["region_policy"] != "reported learned region"].copy()
    selected["label"] = selected["estimator"].str.replace("Open / masked ", "", regex=False)
    selected["label"] = selected["label"] + "\n" + selected["region_policy"].str.replace(" conformal", "", regex=False)
    colors = [COLORS[name] for name in selected["estimator"]]
    x = range(len(selected))
    bars = ax.bar(
        x,
        selected["domain_clipped_area_over_domain"],
        color=colors,
        edgecolor="black",
        linewidth=0.6,
        alpha=0.88,
    )
    ax.set_xticks(list(x))
    ax.set_xticklabels(selected["label"], rotation=35, ha="right")
    ax.set_ylim(0.0, 1.0)
    ax.set_ylabel("Domain-clipped area / domain")
    ax.set_title("Near-nominal conformal area burden")
    clean_axes(ax)
    for bar, coverage in zip(bars, selected["coverage"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.025,
            f"{coverage:.3f}",
            ha="center",
            va="bottom",
            fontsize=7,
        )
    ax.text(
        0.98,
        0.94,
        "Labels show coverage",
        transform=ax.transAxes,
        ha="right",
        va="top",
        fontsize=7,
        color="#333333",
    )


def plot_clipped_area_comparison(ax: plt.Axes, summary: pd.DataFrame) -> None:
    selected = summary[summary["region_policy"] != "reported learned region"].copy()
    selected["short_label"] = (
        selected["estimator"].str.replace("Open / masked ", "", regex=False)
        + "\n"
        + selected["region_policy"].str.replace(" conformal", "", regex=False)
    )
    metrics = [
        ("raw_area_over_domain", "Raw"),
        ("domain_clipped_area_over_domain", "Domain-clipped"),
        ("free_air_clipped_area_over_free_air", "Free-air-clipped"),
    ]
    x = list(range(len(selected)))
    width = 0.24
    palette = ["#9E9E9E", "#56B4E9", "#009E73"]
    for offset, (column, label) in enumerate(metrics):
        positions = [i + (offset - 1) * width for i in x]
        ax.bar(
            positions,
            selected[column],
            width=width,
            label=label,
            color=palette[offset],
            edgecolor="black",
            linewidth=0.4,
            alpha=0.9,
        )
    ax.set_xticks(x)
    ax.set_xticklabels(selected["short_label"], rotation=35, ha="right")
    ax.set_ylim(0.0, 2.2)
    ax.set_ylabel("Area fraction")
    ax.set_title("Raw versus clipped source-region burden")
    clean_axes(ax)
    ax.legend(frameon=False, loc="upper right")


def plot_sensor_radius_sweep(ax: plt.Axes, curve: pd.DataFrame) -> None:
    for sensor_count, group in curve.groupby("sensor_count"):
        group = group.sort_values("domain_clipped_area_over_domain")
        ax.plot(
            group["domain_clipped_area_over_domain"],
            group["coverage"],
            linewidth=1.8,
            marker="o",
            markersize=3.2,
            label=f"{int(sensor_count)} sensors",
        )
    ax.axhline(0.90, color="#333333", linestyle="--", linewidth=0.9)
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.set_xlabel("Domain-clipped area / domain")
    ax.set_ylabel("Empirical source coverage")
    ax.set_title("Sensor-count radius sweeps")
    clean_axes(ax)
    ax.legend(frameon=False, loc="lower right")


def main() -> int:
    configure_style()
    summary = pd.read_csv(SUMMARY_CSV)
    sensor = pd.read_csv(SENSOR_CSV)
    curve = pd.read_csv(PANEL_D_CSV)
    if sensor.empty:
        raise ValueError("Sensor-conditional Figure 7 table is empty.")

    fig, axes = plt.subplots(2, 2, figsize=(7.4, 6.1), constrained_layout=True)
    plot_coverage_tradeoff(axes[0, 0], summary)
    plot_near_nominal_area(axes[0, 1], summary)
    plot_clipped_area_comparison(axes[1, 0], summary)
    plot_sensor_radius_sweep(axes[1, 1], curve)
    for ax, label in zip(axes.flat, ["A", "B", "C", "D"]):
        label_panel(ax, label)

    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    for suffix in (".png", ".pdf", ".tif"):
        out = FIGURE_DIR / f"{OUT_NAME}{suffix}"
        fig.savefig(out, bbox_inches="tight", facecolor="white")
        print(f"WROTE {out}")
    plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
