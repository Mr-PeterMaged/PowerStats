"""
GEN211 Probability & Statistics - Fall 2026 - Lab #1
Topics: data organization, data presentation,
        measures of central tendency and variation.

Student Name : Peter Maged                 Student ID : 240102953

Lab Question:
    Frequency distribution table (6 classes) for the daily power consumption
    (kWh) over 45 days, histogram / frequency polygon / ogive of the class
    frequencies, and mean & variance (population and sample) for raw and
    grouped data.
Assignment Question:
    Histogram / frequency polygon / ogive of the RELATIVE frequencies.

Run:  python lab1_frequency_distribution.py
Needs: numpy, pandas, matplotlib   (pip install numpy pandas matplotlib)
"""
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT_DIR = Path(__file__).resolve().parent / "figures"
OUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------------------------------
# 1) Data organization
# --------------------------------------------------------------------------
data = np.array([
    78, 85, 92, 64, 105, 88, 72, 98, 81,
    110, 69, 75, 83, 90, 94, 101, 86, 79,
    88, 95, 71, 67, 108, 84, 91, 77, 82,
    89, 93, 100, 76, 80, 87, 96, 73, 104,
    68, 82, 88, 92, 85, 74, 97, 81, 89,
])
n = len(data)
k = 6                                   # number of classes
unit = 1                                # data are integers -> unit = 1

data_min, data_max = data.min(), data.max()
data_range = data_max - data_min
width = math.ceil(data_range / k)       # class width (rounded up)
if width * k <= data_range:             # make sure the max value is covered
    width += 1

print("=" * 70)
print("DATA ORGANIZATION")
print("=" * 70)
print(f"n = {n},  min = {data_min},  max = {data_max},  range = {data_range}")
print(f"number of classes k = {k},  class width = ceil({data_range}/{k}) = {width}")
print(f"sorted data: {np.sort(data).tolist()}\n")

lower_limits = data_min + width * np.arange(k)            # 64, 72, ...
upper_limits = lower_limits + width - unit                # 71, 79, ...
lower_bounds = lower_limits - unit / 2                    # 63.5, 71.5, ...
upper_bounds = upper_limits + unit / 2                    # 71.5, 79.5, ...
midpoints = (lower_limits + upper_limits) / 2             # class marks

freq = np.array([np.sum((data >= lo) & (data <= up))
                 for lo, up in zip(lower_limits, upper_limits)])
rel_freq = freq / n
cum_freq = np.cumsum(freq)
cum_rel_freq = np.cumsum(rel_freq)

table = pd.DataFrame({
    "Class Limits": [f"{lo} - {up}" for lo, up in zip(lower_limits, upper_limits)],
    "Class Boundaries": [f"{lo:.1f} - {up:.1f}" for lo, up in zip(lower_bounds, upper_bounds)],
    "Midpoint": midpoints,
    "Frequency": freq,
    "Relative Freq.": rel_freq.round(4),
    "Cumulative Freq.": cum_freq,
    "Cumulative Rel. Freq.": cum_rel_freq.round(4),
})
table.index = range(1, k + 1)
table.index.name = "Class"

print("=" * 70)
print("FREQUENCY DISTRIBUTION TABLE")
print("=" * 70)
with pd.option_context("display.width", 200, "display.max_columns", 20):
    print(table.to_string())
print(f"{'Total':>40}: frequency = {freq.sum()},  relative frequency = {rel_freq.sum():.4f}\n")
table.to_csv(OUT_DIR.parent / "frequency_table.csv", encoding="utf-8-sig")

# --------------------------------------------------------------------------
# 2) Data presentation
# --------------------------------------------------------------------------
edges = np.append(lower_bounds, upper_bounds[-1])         # 63.5 ... 111.5
# frequency polygon: add an empty class before the first and after the last
poly_x = np.concatenate(([midpoints[0] - width], midpoints, [midpoints[-1] + width]))
# ogive: starts at the first lower boundary with 0, plotted at upper boundaries
ogive_x = edges


def draw_histogram(values, ylabel, title, fname, fmt="{:.0f}"):
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(midpoints, values, width=width, edgecolor="black",
                  color="#4C78A8", alpha=0.85)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v, fmt.format(v),
                ha="center", va="bottom", fontsize=9)
    ax.set_xticks(edges)
    ax.set_xlabel("Daily power consumption (kWh) - class boundaries")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / fname, dpi=150)


def draw_polygon(values, ylabel, title, fname):
    y = np.concatenate(([0], values, [0]))
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(poly_x, y, "-o", color="#E45756", linewidth=2)
    ax.set_xticks(poly_x)
    ax.set_xlabel("Daily power consumption (kWh) - class midpoints")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / fname, dpi=150)


def draw_ogive(cum_values, ylabel, title, fname, fmt="{:.0f}"):
    y = np.concatenate(([0], cum_values))
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(ogive_x, y, "-o", color="#54A24B", linewidth=2)
    for xv, yv in zip(ogive_x, y):
        ax.annotate(fmt.format(yv), (xv, yv), textcoords="offset points",
                    xytext=(-12, 6), fontsize=9)
    ax.set_xticks(ogive_x)
    ax.set_xlabel("Daily power consumption (kWh) - upper class boundaries")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / fname, dpi=150)


# Lab question: class frequencies
draw_histogram(freq, "Frequency (days)", "Histogram of class frequencies",
               "lab_1_histogram_frequency.png")
draw_polygon(freq, "Frequency (days)", "Frequency polygon of class frequencies",
             "lab_2_polygon_frequency.png")
draw_ogive(cum_freq, "Cumulative frequency (days)",
           "Ogive of accumulated (cumulative) frequencies", "lab_3_ogive_frequency.png")

# Assignment question: relative frequencies
draw_histogram(rel_freq, "Relative frequency", "Histogram of class relative frequencies",
               "assignment_1_histogram_relative.png", fmt="{:.3f}")
draw_polygon(rel_freq, "Relative frequency",
             "Frequency polygon of class relative frequencies",
             "assignment_2_polygon_relative.png")
draw_ogive(cum_rel_freq, "Cumulative relative frequency",
           "Ogive of accumulated relative frequencies",
           "assignment_3_ogive_relative.png", fmt="{:.3f}")

# --------------------------------------------------------------------------
# 3) Data summarization: mean and variance
# --------------------------------------------------------------------------
# Raw (ungrouped) data
mean_raw = data.sum() / n
ss_raw = np.sum((data - mean_raw) ** 2)
var_pop_raw = ss_raw / n
var_smp_raw = ss_raw / (n - 1)

# Grouped data (every value is replaced by its class midpoint)
mean_grp = np.sum(freq * midpoints) / n
ss_grp = np.sum(freq * (midpoints - mean_grp) ** 2)
var_pop_grp = ss_grp / n
var_smp_grp = ss_grp / (n - 1)

# cross-check with numpy built-ins
assert np.isclose(mean_raw, np.mean(data))
assert np.isclose(var_pop_raw, np.var(data, ddof=0))
assert np.isclose(var_smp_raw, np.var(data, ddof=1))

summary = pd.DataFrame({
    "Mean": [mean_raw, mean_grp],
    "Population variance (sigma^2)": [var_pop_raw, var_pop_grp],
    "Sample variance (s^2)": [var_smp_raw, var_smp_grp],
    "Population std (sigma)": [math.sqrt(var_pop_raw), math.sqrt(var_pop_grp)],
    "Sample std (s)": [math.sqrt(var_smp_raw), math.sqrt(var_smp_grp)],
}, index=["Raw data", "Grouped data"]).round(4)

print("=" * 70)
print("MEAN AND VARIANCE")
print("=" * 70)
print("Raw data    : mean = sum(x)/n,            var = sum((x-mean)^2) / (n or n-1)")
print("Grouped data: mean = sum(f*m)/n,          var = sum(f*(m-mean)^2) / (n or n-1)")
print("              (m = class midpoint, f = class frequency)\n")
with pd.option_context("display.width", 200, "display.max_columns", 20):
    print(summary.T.to_string())
summary.to_csv(OUT_DIR.parent / "mean_variance.csv", encoding="utf-8-sig")
print(f"\nFigures saved in: {OUT_DIR}")

if __name__ == "__main__" and plt.get_backend().lower() not in ("agg",):
    plt.show()
