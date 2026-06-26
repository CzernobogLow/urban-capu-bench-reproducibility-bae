from __future__ import annotations

from pathlib import Path
import math
import re
import textwrap

import numpy as np
import pandas as pd
import matplotlib as mpl

mpl.use("Agg")

import matplotlib.pyplot as plt
from matplotlib import patheffects as pe
from matplotlib.collections import PatchCollection
from matplotlib.colors import LinearSegmentedColormap, ListedColormap
from matplotlib.patches import (
    Circle,
    FancyArrowPatch,
    FancyBboxPatch,
    Rectangle,
)


PACKAGE_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PACKAGE_ROOT / "figures" / "graphical_abstract"

DATA_DIR = PACKAGE_ROOT / "data" / "processed"
TABLE_DIR = PACKAGE_ROOT / "tables"

OUT_STEM = "graphical_abstract"
DPI = 300


PALETTE = {
    "ink": "#17202A",
    "muted": "#5C6670",
    "light": "#F7F9FA",
    "line": "#D9E0E6",
    "building": "#4D5359",
    "building_light": "#B8C0C7",
    "sensor": "#0072B2",
    "source": "#D55E00",
    "wind": "#009E73",
    "capu": "#E69F00",
    "gaussian": "#56B4E9",
    "uq": "#CC79A7",
    "warning": "#D55E00",
}


def configure_matplotlib() -> None:
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 8.0,
            "axes.titlesize": 9.5,
            "axes.labelsize": 7.0,
            "xtick.labelsize": 6.0,
            "ytick.labelsize": 6.0,
            "legend.fontsize": 6.5,
            "figure.dpi": DPI,
            "savefig.dpi": DPI,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "axes.linewidth": 0.6,
        }
    )


def load_inputs() -> dict[str, object]:
    building_mask = np.load(DATA_DIR / "building_mask.npy")
    grid_x = np.load(DATA_DIR / "grid_x_m.npy")
    grid_y = np.load(DATA_DIR / "grid_y_m.npy")
    buildings = pd.read_csv(DATA_DIR / "buildings_osm.csv")
    sensors = pd.read_csv(DATA_DIR / "sensors_aot.csv")
    scenarios = pd.read_csv(DATA_DIR / "scenarios_public.csv")
    evidence = pd.read_csv(TABLE_DIR / "main_evidence_table.csv")
    uq = pd.read_csv(TABLE_DIR / "figure7_cross_strategy_uq_summary.csv")
    return {
        "building_mask": building_mask,
        "grid_x": grid_x,
        "grid_y": grid_y,
        "buildings": buildings,
        "sensors": sensors,
        "scenarios": scenarios,
        "evidence": evidence,
        "uq": uq,
    }


def get_scenario(inputs: dict[str, object]) -> pd.Series:
    scenarios = inputs["scenarios"]
    assert isinstance(scenarios, pd.DataFrame)
    chosen = scenarios.query("sensor_count == 10 and online == True")
    if chosen.empty:
        chosen = scenarios.query("sensor_count == 10")
    if chosen.empty:
        chosen = scenarios
    return chosen.iloc[0]


def scenario_sensor_points(inputs: dict[str, object], scenario: pd.Series) -> pd.DataFrame:
    sensors = inputs["sensors"]
    assert isinstance(sensors, pd.DataFrame)
    ids = [int(item) for item in str(scenario["sensor_ids"]).split(";") if item]
    return sensors[sensors["sensor_id"].isin(ids)].copy()


def source_xy(inputs: dict[str, object], scenario: pd.Series) -> tuple[float, float]:
    grid_x = inputs["grid_x"]
    grid_y = inputs["grid_y"]
    assert isinstance(grid_x, np.ndarray) and isinstance(grid_y, np.ndarray)
    sx = float(grid_x[int(scenario["source_x_idx"])])
    sy = float(grid_y[int(scenario["source_y_idx"])])
    return sx, sy


def make_plume(
    inputs: dict[str, object], scenario: pd.Series, masked: bool = True
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    grid_x = inputs["grid_x"]
    grid_y = inputs["grid_y"]
    mask = inputs["building_mask"]
    assert isinstance(grid_x, np.ndarray) and isinstance(grid_y, np.ndarray)
    assert isinstance(mask, np.ndarray)
    xg, yg = np.meshgrid(grid_x, grid_y)
    sx, sy = source_xy(inputs, scenario)
    u = float(scenario["u_wind_mps"])
    v = float(scenario["v_wind_mps"])
    speed = max(math.hypot(u, v), 1e-6)
    ux, uy = u / speed, v / speed

    dx = xg - sx
    dy = yg - sy
    downwind = dx * ux + dy * uy
    crosswind = -dx * uy + dy * ux
    lateral_sigma = 220.0 + np.maximum(downwind, 0) * 0.18
    axial_decay = 1350.0
    plume = np.exp(-np.maximum(downwind, 0) / axial_decay)
    plume *= np.exp(-(crosswind**2) / (2.0 * lateral_sigma**2))
    plume[downwind < 0] *= 0.05
    plume = plume / (plume.max() + 1e-12)
    if masked:
        plume = plume * (1 - mask)
    return xg, yg, plume


def map_extent(inputs: dict[str, object]) -> list[float]:
    grid_x = inputs["grid_x"]
    grid_y = inputs["grid_y"]
    assert isinstance(grid_x, np.ndarray) and isinstance(grid_y, np.ndarray)
    return [float(grid_x.min()), float(grid_x.max()), float(grid_y.min()), float(grid_y.max())]


def style_axis_as_map(ax: mpl.axes.Axes) -> None:
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)


def panel_title(ax: mpl.axes.Axes, label: str, title: str, subtitle: str | None = None) -> None:
    ax.text(
        0.0,
        1.06,
        label,
        transform=ax.transAxes,
        fontsize=10,
        fontweight="bold",
        color=PALETTE["ink"],
        va="bottom",
    )
    ax.text(
        0.09,
        1.065,
        title,
        transform=ax.transAxes,
        fontsize=9.5,
        fontweight="bold",
        color=PALETTE["ink"],
        va="bottom",
    )
    if subtitle:
        ax.text(
            0.09,
            1.015,
            subtitle,
            transform=ax.transAxes,
            fontsize=6.8,
            color=PALETTE["muted"],
            va="bottom",
        )


def add_building_boxes(ax: mpl.axes.Axes, inputs: dict[str, object], limit: int = 90) -> None:
    buildings = inputs["buildings"]
    assert isinstance(buildings, pd.DataFrame)
    domain = map_extent(inputs)
    inside = buildings[
        (buildings["max_x_m"] >= domain[0])
        & (buildings["min_x_m"] <= domain[1])
        & (buildings["max_y_m"] >= domain[2])
        & (buildings["min_y_m"] <= domain[3])
    ].nlargest(limit, "area_m2")

    patches = [
        Rectangle(
            (float(row.min_x_m), float(row.min_y_m)),
            float(row.max_x_m - row.min_x_m),
            float(row.max_y_m - row.min_y_m),
        )
        for row in inside.itertuples()
    ]
    collection = PatchCollection(
        patches,
        facecolor=PALETTE["building"],
        edgecolor="white",
        linewidth=0.25,
        alpha=0.55,
        zorder=3,
    )
    ax.add_collection(collection)


def draw_public_context(ax: mpl.axes.Axes, inputs: dict[str, object], scenario: pd.Series) -> None:
    extent = map_extent(inputs)
    mask = inputs["building_mask"]
    assert isinstance(mask, np.ndarray)
    cmap = ListedColormap(["#EEF3F5", "#98A3AB"])
    ax.imshow(mask, extent=extent, origin="lower", cmap=cmap, interpolation="nearest", alpha=0.72)
    add_building_boxes(ax, inputs, limit=65)

    sensors = scenario_sensor_points(inputs, scenario)
    ax.scatter(
        sensors["x_m"],
        sensors["y_m"],
        s=16,
        c=PALETTE["sensor"],
        edgecolor="white",
        linewidth=0.5,
        zorder=6,
        label="AoT sensors",
    )
    sx, sy = source_xy(inputs, scenario)
    ax.scatter(
        [sx],
        [sy],
        marker="*",
        s=110,
        c=PALETTE["source"],
        edgecolor="white",
        linewidth=0.8,
        zorder=7,
        label="controlled source",
    )

    u = float(scenario["u_wind_mps"])
    v = float(scenario["v_wind_mps"])
    speed = max(math.hypot(u, v), 1e-6)
    arrow_len = 760
    anchor = (extent[0] + 470, extent[3] - 520)
    ax.add_patch(
        FancyArrowPatch(
            anchor,
            (anchor[0] + arrow_len * u / speed, anchor[1] + arrow_len * v / speed),
            arrowstyle="-|>",
            mutation_scale=12,
            linewidth=1.8,
            color=PALETTE["wind"],
            zorder=8,
        )
    )
    ax.text(
        anchor[0],
        anchor[1] + 180,
        f"NOAA/ASOS wind\n{speed:.1f} m s$^{{-1}}$",
        fontsize=6.8,
        color=PALETTE["wind"],
        ha="left",
        va="bottom",
        zorder=9,
    )

    ax.text(
        0.02,
        0.03,
        "OSM buildings + AoT sensor coordinates\nlocal metric Chicago/UIC grid",
        transform=ax.transAxes,
        fontsize=6.5,
        color=PALETTE["muted"],
        va="bottom",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=PALETTE["line"], lw=0.6, alpha=0.9),
    )
    style_axis_as_map(ax)


def draw_benchmark_task(ax: mpl.axes.Axes, inputs: dict[str, object], scenario: pd.Series) -> None:
    extent = map_extent(inputs)
    mask = inputs["building_mask"]
    assert isinstance(mask, np.ndarray)
    _, _, plume_open = make_plume(inputs, scenario, masked=False)
    _, _, plume_masked = make_plume(inputs, scenario, masked=True)

    plume_cmap = LinearSegmentedColormap.from_list(
        "urban_plume",
        [
            (1.0, 1.0, 1.0, 0.0),
            (0.99, 0.82, 0.45, 0.42),
            (0.91, 0.43, 0.12, 0.82),
            (0.55, 0.08, 0.05, 0.92),
        ],
    )
    leak_cmap = LinearSegmentedColormap.from_list(
        "leaky_plume",
        [
            (1.0, 1.0, 1.0, 0.0),
            (0.34, 0.71, 0.91, 0.22),
            (0.00, 0.45, 0.70, 0.45),
        ],
    )
    ax.imshow(plume_open * mask, extent=extent, origin="lower", cmap=leak_cmap, interpolation="bilinear", vmin=0, vmax=1)
    ax.imshow(plume_masked, extent=extent, origin="lower", cmap=plume_cmap, interpolation="bilinear", vmin=0, vmax=1)
    ax.imshow(mask, extent=extent, origin="lower", cmap=ListedColormap([(1, 1, 1, 0), (0.10, 0.12, 0.14, 0.85)]), interpolation="nearest")

    sensors = scenario_sensor_points(inputs, scenario)
    ax.scatter(sensors["x_m"], sensors["y_m"], s=16, c=PALETTE["sensor"], edgecolor="white", linewidth=0.45, zorder=6)
    sx, sy = source_xy(inputs, scenario)
    ax.scatter([sx], [sy], marker="*", s=115, c=PALETTE["source"], edgecolor="white", linewidth=0.8, zorder=7)

    ax.text(
        0.03,
        0.05,
        "same sparse observations\nknown source truth",
        transform=ax.transAxes,
        fontsize=6.8,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=PALETTE["line"], lw=0.6, alpha=0.92),
    )
    ax.text(
        0.55,
        0.83,
        "hard path-blocking\nsuppresses building\ninterior support",
        transform=ax.transAxes,
        fontsize=6.7,
        color=PALETTE["building"],
        ha="left",
        va="top",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=PALETTE["line"], lw=0.6, alpha=0.88),
    )
    style_axis_as_map(ax)


def add_card(
    ax: mpl.axes.Axes,
    xy: tuple[float, float],
    size: tuple[float, float],
    title: str,
    value: str,
    note: str,
    color: str,
) -> None:
    x, y = xy
    w, h = size
    card = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        facecolor="white",
        edgecolor=PALETTE["line"],
        linewidth=0.8,
        transform=ax.transAxes,
        zorder=2,
    )
    card.set_path_effects([pe.SimplePatchShadow(offset=(1, -1), alpha=0.12), pe.Normal()])
    ax.add_patch(card)
    ax.add_patch(
        Rectangle(
            (x, y),
            0.018,
            h,
            transform=ax.transAxes,
            color=color,
            zorder=3,
            clip_on=False,
        )
    )
    ax.text(x + 0.04, y + h - 0.07, title, transform=ax.transAxes, fontsize=7.4, fontweight="bold", color=PALETTE["ink"], va="top")
    for line_index, line in enumerate(value.splitlines()):
        ax.text(
            x + 0.04,
            y + h - 0.17 - 0.095 * line_index,
            line,
            transform=ax.transAxes,
            fontsize=8.3,
            fontweight="bold",
            color=color,
            va="top",
        )
    if note:
        ax.text(
            x + 0.04,
            y + 0.052,
            textwrap.fill(note, 27),
            transform=ax.transAxes,
            fontsize=5.8,
            color=PALETTE["muted"],
            va="bottom",
        )


def add_point_localization_card(
    ax: mpl.axes.Axes,
    xy: tuple[float, float],
    size: tuple[float, float],
    capu_km: str,
    gaussian_km: str,
) -> None:
    x, y = xy
    w, h = size
    color = PALETTE["source"]
    card = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        facecolor="white",
        edgecolor=PALETTE["line"],
        linewidth=0.8,
        transform=ax.transAxes,
        zorder=2,
    )
    card.set_path_effects([pe.SimplePatchShadow(offset=(1, -1), alpha=0.12), pe.Normal()])
    ax.add_patch(card)
    ax.add_patch(
        Rectangle(
            (x, y),
            0.018,
            h,
            transform=ax.transAxes,
            color=color,
            zorder=3,
            clip_on=False,
        )
    )

    label_x = x + 0.04
    value_x = x + 0.155
    line_1_y = y + h - 0.168
    line_2_y = y + h - 0.253
    line_3_y = y + h - 0.311

    ax.text(x + 0.04, y + h - 0.07, "Point localization", transform=ax.transAxes, fontsize=7.4, fontweight="bold", color=PALETTE["ink"], va="top")
    ax.text(label_x, line_1_y, "CAPU", transform=ax.transAxes, fontsize=8.1, fontweight="bold", color=color, va="top")
    ax.text(value_x, line_1_y, capu_km, transform=ax.transAxes, fontsize=8.1, fontweight="bold", color=color, va="top")
    ax.text(label_x, line_2_y, "Masked Gaussian", transform=ax.transAxes, fontsize=7.9, fontweight="bold", color=color, va="top")
    ax.text(value_x, line_3_y, gaussian_km, transform=ax.transAxes, fontsize=7.9, fontweight="bold", color=color, va="top")


def metric_value(evidence: pd.DataFrame, method: str, column: str) -> str:
    row = evidence[evidence["Method"].str.lower() == method.lower()]
    if row.empty:
        return "NA"
    return str(row.iloc[0][column])


def metric_km_label(value: str) -> str:
    if value is None:
        return "NA"
    text = str(value).strip()
    match = re.search(r"[-+]?\d*\.?\d+", text)
    if not match:
        return "NA"
    number = float(match.group(0))
    if "km" in text.lower():
        return f"{number:.2f} km"
    return f"{number / 1000:.2f} km"


def draw_diagnostics(ax: mpl.axes.Axes, inputs: dict[str, object]) -> None:
    evidence = inputs["evidence"]
    uq = inputs["uq"]
    assert isinstance(evidence, pd.DataFrame) and isinstance(uq, pd.DataFrame)
    ax.set_axis_off()
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    capu_error = metric_value(evidence, "CAPU full", "Source error (m)")
    gaussian_error = metric_value(evidence, "Masked Gaussian plume", "Source error (m)")
    open_leak = metric_value(evidence, "Open Gaussian plume", "Wall leakage")
    masked_leak = metric_value(evidence, "Masked Gaussian plume", "Wall leakage")
    capu_reported = uq[(uq["estimator"] == "CAPU") & (uq["region_policy"] == "reported learned region")]
    gauss_conf = uq[(uq["estimator"] == "Open / masked Gaussian") & (uq["region_policy"] == "fold conformal")]
    capu_cov = float(capu_reported["coverage"].iloc[0]) if not capu_reported.empty else float("nan")
    gauss_area = float(gauss_conf["domain_clipped_area_over_domain"].iloc[0]) if not gauss_conf.empty else float("nan")

    add_point_localization_card(
        ax,
        (0.02, 0.57),
        (0.44, 0.34),
        metric_km_label(capu_error),
        metric_km_label(gaussian_error),
    )
    add_card(
        ax,
        (0.54, 0.57),
        (0.44, 0.34),
        "Physical support",
        f"Open leakage {float(open_leak):.3f}\nMasked leakage {float(masked_leak):.3f}",
        "",
        PALETTE["building"],
    )
    add_card(
        ax,
        (0.02, 0.14),
        (0.44, 0.34),
        "Temporal access",
        "online only\nnot retrospective",
        "",
        PALETTE["wind"],
    )
    add_card(
        ax,
        (0.54, 0.14),
        (0.44, 0.34),
        "Source-region UQ",
        f"CAPU coverage {capu_cov:.2f}\nConformal area {gauss_area:.2f}",
        "",
        PALETTE["uq"],
    )

    ax.text(
        0.50,
        0.03,
        "Central message: evaluate localization, support, temporal validity, and calibrated area separately.",
        transform=ax.transAxes,
        fontsize=7.2,
        color=PALETTE["ink"],
        fontweight="bold",
        ha="center",
        va="bottom",
    )


def draw_pipeline_arrows(fig: mpl.figure.Figure) -> None:
    for start, end in [((0.334, 0.53), (0.398, 0.53)), ((0.646, 0.53), (0.704, 0.53))]:
        fig.add_artist(
            FancyArrowPatch(
                start,
                end,
                transform=fig.transFigure,
                arrowstyle="-|>",
                mutation_scale=18,
                linewidth=1.8,
                color=PALETTE["muted"],
                zorder=20,
            )
        )


def create_figure(inputs: dict[str, object]) -> mpl.figure.Figure:
    configure_matplotlib()
    scenario = get_scenario(inputs)

    fig = plt.figure(figsize=(13.28, 5.31), dpi=DPI, facecolor="white")
    gs = fig.add_gridspec(
        nrows=1,
        ncols=3,
        left=0.035,
        right=0.985,
        top=0.80,
        bottom=0.13,
        wspace=0.22,
        width_ratios=[1.05, 1.05, 1.02],
    )

    title = "Sparse urban source inversion needs separable diagnostics"
    subtitle = (
        "Urban-CAPU-Bench combines public city geometry, sparse sensors, wind context, "
        "and controlled source truth to test where inverse estimates fail."
    )
    fig.text(0.035, 0.945, title, fontsize=18, fontweight="bold", color=PALETTE["ink"], ha="left", va="top")
    fig.text(0.035, 0.895, subtitle, fontsize=8.4, color=PALETTE["muted"], ha="left", va="top")

    ax0 = fig.add_subplot(gs[0, 0])
    panel_title(ax0, "1", "Public urban context", "OSM + AoT + NOAA/ASOS")
    draw_public_context(ax0, inputs, scenario)

    ax1 = fig.add_subplot(gs[0, 1])
    panel_title(ax1, "2", "Controlled sparse inverse task", "source truth + building mask")
    draw_benchmark_task(ax1, inputs, scenario)

    ax2 = fig.add_subplot(gs[0, 2])
    panel_title(ax2, "3", "Separated benchmark axes", "no single success metric")
    draw_diagnostics(ax2, inputs)

    draw_pipeline_arrows(fig)

    fig.text(
        0.035,
        0.055,
        "Generated from processed Urban-CAPU-Bench data; visual form is deterministic Python/Matplotlib/GIS-style plotting, not generative AI artwork.",
        fontsize=6.7,
        color=PALETTE["muted"],
        ha="left",
        va="bottom",
    )
    return fig


def save_outputs(fig: mpl.figure.Figure) -> list[Path]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    outputs = [
        OUT_DIR / f"{OUT_STEM}.pdf",
        OUT_DIR / f"{OUT_STEM}.svg",
        OUT_DIR / f"{OUT_STEM}.png",
        OUT_DIR / f"{OUT_STEM}.tif",
    ]
    fig.savefig(outputs[0], bbox_inches="tight", facecolor="white")
    fig.savefig(outputs[1], bbox_inches="tight", facecolor="white")
    fig.savefig(outputs[2], dpi=DPI, bbox_inches="tight", facecolor="white")
    fig.savefig(
        outputs[3],
        dpi=DPI,
        bbox_inches="tight",
        facecolor="white",
        pil_kwargs={"compression": "tiff_lzw"},
    )
    return outputs


def write_provenance(outputs: list[Path]) -> None:
    provenance = f"""# Graphical Abstract Provenance

Generated by `code/create_graphical_abstract.py`.

## Purpose

This graphical abstract condenses the final manuscript's Figure 1 construction logic into a single submission-ready visual: public urban context, controlled sparse source-truth task, and separated benchmark diagnostics.

## Inputs

- `data/processed/building_mask.npy`
- `data/processed/grid_x_m.npy`
- `data/processed/grid_y_m.npy`
- `data/processed/buildings_osm.csv`
- `data/processed/sensors_aot.csv`
- `data/processed/scenarios_public.csv`
- `tables/main_evidence_table.csv`
- `tables/figure7_cross_strategy_uq_summary.csv`

## Outputs

{chr(10).join(f'- `{path.name}`' for path in outputs)}

## Notes

- The figure was produced using deterministic Python, Matplotlib, Numpy, and Pandas.
- The current local Python environment does not include GeoPandas/Shapely/PyProj. The script therefore uses the processed local metric GIS coordinates and raster mask directly. The resulting map is still geospatially grounded in the project coordinate system.
- No generative image model or AI-assisted artwork generator was used.
- Figure 1 in the final manuscript motivated the graphical abstract's data-flow structure, while the evidence cards use manuscript result tables.
"""
    (OUT_DIR / "graphical_abstract_provenance.md").write_text(provenance, encoding="utf-8", newline="\n")


def main() -> None:
    inputs = load_inputs()
    fig = create_figure(inputs)
    outputs = save_outputs(fig)
    write_provenance(outputs)
    plt.close(fig)
    print("Generated graphical abstract outputs:")
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
