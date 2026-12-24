# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW hsw_ph3_08 contact-mode manuscript v0.2.

v0.2 redraw: primary denominator is the officially reported TOTAL (tshare_* columns),
the nine-category denominator (share_*) is kept only as a sensitivity analysis.
All plotted values are read from the stage-2 outputs (results_v02_revision.json,
contact_panel.csv) and asserted against the manuscript v0.2 values.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
figures/figure_sources.json (v0.2), figures/figure_captions.md (v0.2).
v0.1 (nine-category denominator) figures are archived in
figures/v01_nine_category_denominator/.
"""
import json
import statistics as st
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat接触方式"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))
res2 = json.loads((ST2 / "results_v02_revision.json").read_text(encoding="utf-8"))
panel = pd.read_csv(ST2 / "contact_panel.csv")
assert res2["denominator_primary"].startswith("TOTAL")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
GREY = "#8C8C8C"
PURPLE = "#6A3D9A"

sources = {"manuscript": "Manuscript_draft_v0.2.md",
           "generated_by": "make_figures_v02.py",
           "denominator_primary": "officially reported total (TOTAL, tshare_* columns)",
           "denominator_sensitivity": "nine-category sum (share_* columns, archived v0.1 figures)",
           "v01_archive": "figures/v01_nine_category_denominator/"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


def q1q3(v):
    sv = sorted(v)
    n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def tcol(sev, cat):
    return "tshare_" + cat.lower() + ("_ge4" if sev == "D_GE4" else "_fat")


# ---------- shared data checks against the manuscript v0.2 ----------
assert len(panel) == 341 and panel["geo"].nunique() == 31
assert panel["year"].min() == 2014 and panel["year"].max() == 2024
assert int((panel["total_ge4"] > 0).sum()) == 335
assert int((panel["total_fat"] > 0).sum()) == 335
assert int(panel["valid_ge4"].sum()) == 318
assert int(panel["valid_fat"].sum()) == 316
assert int(panel["main_ge4"].sum()) == 264
assert int(panel["main_ge4_b_incl"].sum()) == 294
assert int(panel["main_fat"].sum()) == 194
assert int(panel["main_fat_b_incl"].sum()) == 217
assert int(panel["flag_b"].sum()) == 36
assert int(((panel["flag_b"] == 1) & (panel["year"] == 2020)).sum()) == 29
ge4_valid = panel[panel["valid_ge4"] == 1]
fat_valid = panel[panel["valid_fat"] == 1]
assert int(((ge4_valid["resid_share_ge4"] <= 0.2)).sum()) == 294
assert int(((ge4_valid["resid_share_ge4"] > 0.2)).sum()) == 24
assert int(((fat_valid["resid_share_fat"] <= 0.2)).sum()) == 270
assert int(((fat_valid["resid_share_fat"] > 0.2)).sum()) == 46
assert int(((fat_valid["resid_share_fat"] <= 0.2) & (fat_valid["total_fat"] >= 20)).sum()) == 217
assert int(((fat_valid["resid_share_fat"] <= 0.2) & (fat_valid["total_fat"] < 20)).sum()) == 53
assert int(((ge4_valid["resid_share_ge4"] <= 0.2) & (ge4_valid["flag_b"] == 0)).sum()) == 264
assert int(((fat_valid["resid_share_fat"] <= 0.2) & (fat_valid["total_fat"] >= 20)
            & (fat_valid["flag_b"] == 0)).sum()) == 194

flow = res["sample_flow"]
assert flow["grid_country_years"] == 341 and flow["countries"] == 31
assert flow["ge4_total_pos"] == 335 and flow["fat_total_pos"] == 335
assert flow["ge4_valid"] == 318 and flow["fat_valid"] == 316
assert flow["ge4_main"] == 264 and flow["ge4_main_countries"] == 29
assert flow["ge4_main_2024"] == 26
assert flow["fat_main"] == 194 and flow["fat_main_countries"] == 26
assert flow["fat_main_2024"] == 19
assert flow["flag_b_country_years"] == 36
assert flow["flag_b_by_year"]["2020"] == 29
assert res2["assertions_all_ok"] is True

cats = res2["categories"]
assert cats == ["CMI10", "CMI20", "CMI30", "CMI40", "CMI50", "CMI60", "CMI70", "CMI80", "CMI90"]

# v0.2 TOTAL-denominator headline values (manuscript v0.2)
y24t = res2["y2024_total"]
assert y24t["D_GE4"]["n_countries"] == 26 and y24t["FAT"]["n_countries"] == 19
assert abs(y24t["D_GE4"]["CMI30"]["median"] - 0.3073) < 1e-9
assert abs(y24t["D_GE4"]["CMI50"]["median"] - 0.1648) < 1e-9
assert abs(y24t["D_GE4"]["CMI70"]["median"] - 0.1624) < 1e-9
assert abs(y24t["D_GE4"]["CMI40"]["median"] - 0.1467) < 1e-9
assert abs(y24t["FAT"]["CMI30"]["median"] - 0.2800) < 1e-9
assert abs(y24t["FAT"]["CMI40"]["median"] - 0.2500) < 1e-9
assert abs(y24t["FAT"]["CMI60"]["median"] - 0.1856) < 1e-9

poolt = res2["pooled_total"]
assert poolt["D_GE4"]["n_countries"] == 29 and poolt["D_GE4"]["CMI30"]["n"] == 264
assert abs(poolt["D_GE4"]["CMI30"]["median"] - 0.2867) < 1e-9
assert abs(poolt["D_GE4"]["CMI40"]["median"] - 0.1542) < 1e-9
assert poolt["FAT"]["n_countries"] == 26 and poolt["FAT"]["CMI40"]["n"] == 194
assert abs(poolt["FAT"]["CMI40"]["median"] - 0.2871) < 1e-9
assert abs(poolt["FAT"]["CMI30"]["median"] - 0.2282) < 1e-9

annt = res2["annual_medians_total"]
assert annt["D_GE4"]["2014"]["n"] == 27 and abs(annt["D_GE4"]["2014"]["CMI30"] - 0.2745) < 1e-9
assert abs(annt["D_GE4"]["2014"]["CMI40"] - 0.1629) < 1e-9
assert annt["D_GE4"]["2024"]["n"] == 26 and abs(annt["D_GE4"]["2024"]["CMI30"] - 0.3073) < 1e-9
assert abs(annt["D_GE4"]["2024"]["CMI40"] - 0.1467) < 1e-9
assert annt["D_GE4"]["2020"]["n"] == 1 and abs(annt["D_GE4"]["2020"]["CMI30"] - 0.3153) < 1e-9
assert annt["FAT"]["2014"]["n"] == 21 and abs(annt["FAT"]["2014"]["CMI40"] - 0.2885) < 1e-9
assert abs(annt["FAT"]["2014"]["CMI30"] - 0.2000) < 1e-9
assert annt["FAT"]["2024"]["n"] == 19 and abs(annt["FAT"]["2024"]["CMI30"] - 0.2800) < 1e-9
assert abs(annt["FAT"]["2024"]["CMI40"] - 0.2500) < 1e-9
assert annt["FAT"]["2020"]["n"] == 1 and abs(annt["FAT"]["2020"]["CMI40"] - 0.1667) < 1e-9

fm = res2["fat_minus_ge4_total"]
assert fm["pooled"]["n_pairs"] == 183 and fm["pooled"]["n_countries"] == 25
assert abs(fm["pooled"]["CMI40"]["diff_median"] - 0.1367) < 1e-9
assert [round(x, 4) for x in fm["pooled"]["CMI40"]["ci95"]] == [0.1086, 0.1697, 0.1367]
assert abs(fm["pooled"]["CMI50"]["diff_median"] + 0.1274) < 1e-9
assert abs(fm["pooled"]["CMI70"]["diff_median"] + 0.1348) < 1e-9
assert abs(fm["pooled"]["CMI60"]["diff_median"] - 0.0828) < 1e-9
assert abs(fm["pooled"]["CMI30"]["diff_median"] + 0.0566) < 1e-9
assert fm["y2024"]["n_pairs"] == 16
assert abs(fm["y2024"]["CMI40"]["diff_median"] - 0.1324) < 1e-9
assert [round(x, 4) for x in fm["y2024"]["CMI40"]["ci95"]] == [0.0906, 0.1533, 0.1324]
assert abs(fm["y2024"]["CMI50"]["diff_median"] + 0.1362) < 1e-9
assert abs(fm["y2024"]["CMI70"]["diff_median"] + 0.1398) < 1e-9
assert fm["y2024"]["CMI40"]["n_up"] == 16 and fm["y2024"]["CMI40"]["n_down"] == 0
for c in cats:
    assert fm["pooled"][c].get("ci95") is not None
    assert fm["y2024"][c].get("ci95") is not None

# 2024 main samples from panel (TOTAL denominator)
g24 = panel[(panel["year"] == 2024) & (panel["main_ge4"] == 1)].copy()
f24 = panel[(panel["year"] == 2024) & (panel["main_fat"] == 1)].copy()
assert len(g24) == 26 and len(f24) == 19
g24["v"] = g24["tshare_cmi30_ge4"]
f24["v"] = f24["tshare_cmi40_fat"]
g24s = g24.sort_values("v").reset_index(drop=True)
f24s = f24.sort_values("v").reset_index(drop=True)
assert g24s.iloc[0]["geo"] == "HU" and abs(g24s.iloc[0]["v"] - 0.200420) < 1e-5
assert g24s.iloc[-1]["geo"] == "CH" and abs(g24s.iloc[-1]["v"] - 0.516064) < 1e-5
assert f24s.iloc[0]["geo"] == "NL" and abs(f24s.iloc[0]["v"] - 0.076923) < 1e-5
assert f24s.iloc[-1]["geo"] == "BG" and abs(f24s.iloc[-1]["v"] - 0.412500) < 1e-5
assert abs(round(float(g24s["v"].median()), 4) - 0.3073) < 1e-9
assert abs(round(float(f24s["v"].median()), 4) - 0.2500) < 1e-9

# ---------- Figure 1. Sample construction flow diagram ----------
def box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#333333", fs=9.0, weight="normal"):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.18",
                       linewidth=1.1, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.5,
            fontweight=weight)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=11,
                                 linewidth=1.1, color="#333333"))


fig, ax = plt.subplots(figsize=(6.8, 7.7))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12.6)
ax.axis("off")

box(ax, 5.0, 11.55, 8.9, 1.45,
    "Eurostat ESAW hsw_ph3_08 · accidents by contact mode of injury\n"
    "NACE TOTAL · 31 European countries, 2014–2024\n"
    "341 potential country-years (31 countries × 11 years)",
    fc="#EAF2FA", fs=7.7, weight="bold")
arrow(ax, 5.0, 10.82, 5.0, 10.25)
box(ax, 5.0, 9.62, 8.9, 1.15,
    "Country-years with a total count reported\n"
    "D_GE4: 335 · FAT: 335 (total not reported in 6 / 6 country-years)",
    fc="#FFFFFF", fs=8.4)
arrow(ax, 5.0, 9.04, 5.0, 8.45)
box(ax, 5.0, 7.78, 8.9, 1.25,
    "Valid contact-mode composition (nine categories sum > 0)\n"
    "D_GE4: 318 · FAT: 316\n"
    "excluded (all category counts zero or missing): D_GE4 17, FAT 19",
    fc="#FFFFFF", fs=7.9)
arrow(ax, 4.65, 7.15, 2.75, 6.55)
arrow(ax, 5.35, 7.15, 7.25, 6.55)

box(ax, 2.55, 5.85, 4.45, 1.15,
    "Residual share ≤ 0.20\n294 country-years\nexcluded: 24 above 0.20",
    fc="#E8F5EF", ec=GREEN, fs=8.0)
box(ax, 7.45, 5.85, 4.45, 1.15,
    "Residual share ≤ 0.20\n270 country-years\nexcluded: 46 above 0.20",
    fc="#E8F5EF", ec=GREEN, fs=8.0)
arrow(ax, 2.55, 5.27, 2.55, 4.62)
arrow(ax, 7.45, 5.27, 7.45, 4.87)
box(ax, 2.55, 4.08, 4.45, 1.05,
    "Exclude break-in-series flag\n30 flagged country-years excluded",
    fc="#FBEEE6", fs=7.9)
box(ax, 7.45, 4.42, 4.45, 0.88,
    "≥ 20 fatal accidents: 217 country-years\n53 country-years below 20 excluded",
    fc="#FBEEE6", fs=7.9)
arrow(ax, 7.45, 3.98, 7.45, 3.58)
box(ax, 7.45, 3.22, 4.45, 0.72,
    "Exclude break-in-series flag: 23 excluded",
    fc="#FBEEE6", fs=7.9)
arrow(ax, 2.55, 3.55, 2.55, 2.62)
arrow(ax, 7.45, 2.86, 7.45, 2.62)
box(ax, 2.55, 1.95, 4.45, 1.32,
    "Main sample D_GE4\n264 country-years · 29 countries\n2024: 26 countries",
    fc="#E8F5EF", ec=GREEN, fs=8.5, weight="bold")
box(ax, 7.45, 1.95, 4.45, 1.32,
    "Main sample FAT\n≥ 20 fatal accidents, no break flag\n194 country-years · 26 countries\n2024: 19 countries",
    fc="#E8F5EF", ec=GREEN, fs=7.8, weight="bold")
ax.text(5.0, 0.55,
        "Break-in-series flag (b): 36 country-years — 2020 (29 countries) and 7 in other years.\n"
        "Contact-mode shares use the officially reported total as denominator; nine-category sum = sensitivity; 2020 keeps one country per severity.\n"
        "2024 exclusions: D_GE4 Czechia (all zero), France (30.7%), Norway (83.5%), Portugal (27.3%);\n"
        "FAT Czechia and Ireland (all zero), 3 countries residual > 20%, 6 countries < 20 fatal accidents.",
        ha="center", va="center", fontsize=6.3, color="#444444", linespacing=1.45)
save(fig, "Figure1", {
    "kind": "flow_diagram",
    "data": "contact_panel.csv (valid_ge4, valid_fat, main_ge4, main_ge4_b_incl, main_fat, main_fat_b_incl, flag_b, fat_min20) and results_stage2.json (sample_flow)",
    "denominator": "reported total (TOTAL), nine-category sum as sensitivity",
    "nodes": {
        "potential_country_years": 341,
        "total_ge4_reported": 335,
        "total_fat_reported": 335,
        "valid_ge4": 318,
        "valid_fat": 316,
        "excluded_all_zero_ge4": 17,
        "excluded_all_zero_fat": 19,
        "ge4_resid_le_0.20": 294,
        "ge4_excluded_resid_gt20": 24,
        "fat_resid_le_0.20": 270,
        "fat_excluded_resid_gt20": 46,
        "fat_ge20": 217,
        "fat_excluded_below20": 53,
        "ge4_main": 264,
        "fat_main": 194,
        "ge4_flag_excluded": 30,
        "fat_flag_excluded": 23,
        "main_ge4_countries": 29,
        "main_fat_countries": 26,
        "main_ge4_2024": 26,
        "main_fat_2024": 19,
        "flag_b_country_years": 36,
        "flag_b_2020_countries": 29,
    },
})

# ---------- Figure 2. Annual median contact-mode share with IQR, main sample (TOTAL) ----------
years = list(range(2014, 2025))
breaks = [2020]


def annual_stats(sev, flag, cats_):
    d = panel[panel[flag] == 1]
    out = {"n": []}
    for k in cats_:
        out[k] = {"median": [], "q1": [], "q3": []}
    for y in years:
        sub = d[d["year"] == y]
        out["n"].append(len(sub))
        ref = annt[sev][str(y)]
        assert len(sub) == ref["n"]
        for k in cats_:
            vals = sub[tcol(sev, k)].tolist()
            m = round(st.median(vals), 4)
            assert abs(m - ref[k]) < 1e-9, (sev, y, k, m, ref[k])
            q1, q3 = q1q3(vals) if len(vals) > 1 else (m, m)
            out[k]["median"].append(m)
            out[k]["q1"].append(q1)
            out[k]["q3"].append(q3)
    return out


g4a = annual_stats("D_GE4", "main_ge4", ["CMI30", "CMI40"])
fata = annual_stats("FAT", "main_fat", ["CMI30", "CMI40"])
assert g4a["n"][0] == 27 and g4a["n"][-1] == 26 and g4a["n"][6] == 1
assert fata["n"][0] == 21 and fata["n"][-1] == 19 and fata["n"][6] == 1

all_vals = []
for s in (g4a["CMI30"], g4a["CMI40"], fata["CMI30"], fata["CMI40"]):
    all_vals += s["q1"] + s["q3"] + s["median"]
ymin = 0.05 * int((min(all_vals) - 0.02) / 0.05)
ymax = 0.05 * int((max(all_vals) + 0.06) / 0.05) + 0.05

fig, ax = plt.subplots(figsize=(7.0, 4.8))
for y in breaks:
    ax.axvspan(y - 0.45, y + 0.45, color="#EDEDED", zorder=0)

series_specs = (
    (g4a["CMI30"], BLUE, "o", "D_GE4 · CMI30 impact with a stationary object"),
    (g4a["CMI40"], GREEN, "^", "D_GE4 · CMI40 struck by a moving object"),
    (fata["CMI30"], ORANGE, "s", "FAT · CMI30 impact with a stationary object"),
    (fata["CMI40"], PURPLE, "D", "FAT · CMI40 struck by a moving object"),
)
isbreak = np.array([y in breaks for y in years])
for s, col, mk, lab in series_specs:
    med = np.array(s["median"])
    q1 = np.array(s["q1"])
    q3 = np.array(s["q3"])
    xx = np.array(years)[~isbreak]
    ax.errorbar(xx, med[~isbreak],
                yerr=[med[~isbreak] - q1[~isbreak], q3[~isbreak] - med[~isbreak]],
                fmt=mk + "-", color=col, ecolor=col, elinewidth=1.1, capsize=2.4,
                markersize=4.0, linewidth=1.35, zorder=3, label=lab)
    ax.plot(np.array(years)[isbreak], med[isbreak], marker=mk, mfc="white", mec=col,
            markersize=5.0, linestyle="none", zorder=4)
ax.plot([], [], marker="o", mfc="white", mec="#444444", linestyle="none",
        markersize=5.0, label="2020: one country per severity (not connected)")

ax.set_xlabel("Year (number of countries below each tick: D_GE4 / FAT)")
ax.set_ylabel("Share of the reported total (proportion)")
ax.set_xticks(years)
ax.set_xticklabels([f"{y}\n{nd}/{nf}" for y, nd, nf in zip(years, g4a["n"], fata["n"])],
                   fontsize=6.2)
ax.set_ylim(ymin, ymax)
ax.tick_params(axis="y", labelsize=7.4)
ax.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax.set_title("Median contact-mode share with interquartile range, main sample, 2014–2024",
             fontsize=9.8, pad=26)
ax.text(0.5, 1.015,
        "2014 → 2024 median:  D_GE4 CMI30 27.45% → 30.73% · CMI40 16.29% → 14.67%  ·  "
        "FAT CMI30 20.00% → 28.00% · CMI40 28.85% → 25.00%",
        transform=ax.transAxes, ha="center", va="bottom", fontsize=6.5, color="#333333")
ax.legend(loc="upper center", frameon=True, framealpha=0.96, edgecolor="#D0D0D0",
          fontsize=6.4, ncol=2, borderpad=0.5, labelspacing=0.35, columnspacing=1.2)
save(fig, "Figure2", {
    "kind": "annual_distribution",
    "denominator": "reported total (TOTAL, tshare_*)",
    "data": "contact_panel.csv (main_ge4, main_fat, tshare_*) and results_v02_revision.json (annual_medians_total)",
    "years": years,
    "n_d_ge4": g4a["n"],
    "n_fat": fata["n"],
    "D_GE4": {k: {kk: list(map(float, g4a[k][kk])) for kk in ("median", "q1", "q3")}
              for k in ("CMI30", "CMI40")},
    "FAT": {k: {kk: list(map(float, fata[k][kk])) for kk in ("median", "q1", "q3")}
            for k in ("CMI30", "CMI40")},
    "separate_year": 2020,
})

# ---------- Figure 3. Country-specific contact-mode share, 2024 (TOTAL) ----------
d3 = g24s
f3 = f24s
fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.2, 7.4), sharex=True,
                               gridspec_kw={"width_ratios": [1.0, 0.9], "wspace": 0.28})

ypos = np.arange(len(d3))
axa.hlines(ypos, 0, d3["v"], color="#DCE7F1", linewidth=1.2, zorder=1)
axa.scatter(d3["v"], ypos, s=28, color=BLUE, edgecolor="white",
            linewidth=0.5, zorder=4)
med5 = float(d3["v"].median())
axa.axvline(med5, color=BLUE, linestyle="--", linewidth=0.9, alpha=0.7, zorder=2)
axa.set_yticks(ypos)
axa.set_yticklabels(d3["geo"].tolist(), fontsize=7.0)
axa.set_xlim(0, 0.60)
axa.set_ylim(-0.7, len(d3) - 0.3)
axa.set_xlabel("Share of the reported total, 2024 (proportion)", fontsize=8.4)
axa.set_title("A. D_GE4 · CMI30 impact with a stationary object\nn = 26 · dashed line = median 30.73%",
              fontsize=8.8)
axa.grid(axis="x", color="#E0E0E0", linewidth=0.6)
vmin_g, vmax_g = float(d3.iloc[0]["v"]), float(d3.iloc[-1]["v"])
axa.annotate(f"{d3.iloc[0]['geo']} {vmin_g * 100:.1f}%", (vmin_g, 0),
             textcoords="offset points", xytext=(6, 0), va="center",
             fontsize=6.4, color=BLUE)
axa.annotate(f"{d3.iloc[-1]['geo']} {vmax_g * 100:.1f}%", (vmax_g, len(d3) - 1),
             textcoords="offset points", xytext=(-6, 0), ha="right", va="center",
             fontsize=6.4, color=BLUE)

yposf = np.arange(len(f3))
axb.hlines(yposf, 0, f3["v"], color="#F7E1D3", linewidth=1.2, zorder=1)
axb.scatter(f3["v"], yposf, s=30, color=ORANGE, marker="D", edgecolor="white",
            linewidth=0.5, zorder=4)
med7 = float(f3["v"].median())
axb.axvline(med7, color=ORANGE, linestyle="--", linewidth=0.9, alpha=0.7, zorder=2)
axb.set_yticks(yposf)
axb.set_yticklabels(f3["geo"].tolist(), fontsize=7.0)
axb.set_xlim(0, 0.60)
axb.set_ylim(-0.7, len(f3) - 0.3)
axb.set_xlabel("Share of the reported total, 2024 (proportion)", fontsize=8.4)
axb.set_title("B. FAT · CMI40 struck by a moving object\nn = 19 · dashed line = median 25.00%",
              fontsize=8.8)
axb.grid(axis="x", color="#E0E0E0", linewidth=0.6)
vmin_f, vmax_f = float(f3.iloc[0]["v"]), float(f3.iloc[-1]["v"])
axb.annotate(f"{f3.iloc[0]['geo']} {vmin_f * 100:.1f}%", (vmin_f, 0),
             textcoords="offset points", xytext=(6, 0), va="center",
             fontsize=6.4, color=ORANGE)
axb.annotate(f"{f3.iloc[-1]['geo']} {vmax_f * 100:.1f}%", (vmax_f, len(f3) - 1),
             textcoords="offset points", xytext=(-6, 0), ha="right", va="center",
             fontsize=6.4, color=ORANGE)
for a in (axa, axb):
    a.tick_params(axis="x", labelsize=7.0)
    a.set_xticks(np.arange(0, 0.61, 0.1))
fig.suptitle("Country-specific contact-mode share in 2024, ordered by country-specific share",
             fontsize=9.8, y=0.995)
save(fig, "Figure3", {
    "kind": "country_dot_plot",
    "denominator": "reported total (TOTAL, tshare_*)",
    "data": "contact_panel.csv 2024 main_ge4 rows (26) and main_fat rows (19)",
    "panel_A": {
        "metric": "tshare_cmi30_ge4", "n": 26,
        "countries_ordered": d3["geo"].tolist(),
        "values": [round(float(v), 4) for v in d3["v"]],
        "median": round(med5, 4),
        "min": [d3.iloc[0]["geo"], round(vmin_g, 6)],
        "max": [d3.iloc[-1]["geo"], round(vmax_g, 6)],
    },
    "panel_B": {
        "metric": "tshare_cmi40_fat", "n": 19,
        "countries_ordered": f3["geo"].tolist(),
        "values": [round(float(v), 4) for v in f3["v"]],
        "median": round(med7, 4),
        "min": [f3.iloc[0]["geo"], round(vmin_f, 6)],
        "max": [f3.iloc[-1]["geo"], round(vmax_f, 6)],
    },
})

# ---------- Figure 4. FAT minus D_GE4 difference by category, pooled and 2024 (TOTAL) ----------
names = {
    "CMI10": "Voltage, temperature or substances",
    "CMI20": "Drowning, burial or engulfment",
    "CMI30": "Impact with a stationary object",
    "CMI40": "Struck by a moving object",
    "CMI50": "Sharp or rough material",
    "CMI60": "Trapped or crushed",
    "CMI70": "Physical or mental stress",
    "CMI80": "Bite or kick",
    "CMI90": "Other contacts",
}
fmp = fm["pooled"]
fm24 = fm["y2024"]
order = sorted(cats, key=lambda c: fmp[c]["diff_median"])
ypos = np.arange(len(order))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 4.7), sharey=True,
                               gridspec_kw={"width_ratios": [1.0, 1.0], "wspace": 0.10})


def plot_diff(ax, block, col, mk, title):
    for i, c in enumerate(order):
        d = block[c]
        med = d["diff_median"]
        ci = d.get("ci95")
        if ci is not None:
            ax.errorbar(med, i, xerr=[[med - ci[0]], [ci[1] - med]],
                        fmt=mk, color=col, ecolor=col, elinewidth=1.2,
                        capsize=2.6, markersize=5.0, zorder=4)
            hi, lo = ci[1], ci[0]
        else:
            ax.plot(med, i, marker=mk, color=col, linestyle="none",
                    markersize=5.0, zorder=4)
            hi = lo = med
        lab = f"{med * 100:+.1f}"
        if med >= 0:
            ax.text(hi + 0.010, i, lab, ha="left", va="center", fontsize=6.0,
                    color="#333333")
        else:
            ax.text(lo - 0.010, i, lab, ha="right", va="center", fontsize=6.0,
                    color="#333333")
    ax.axvline(0, color="#333333", linewidth=0.9)
    ax.set_xlim(-0.30, 0.30)
    ax.set_xticks(np.arange(-0.2, 0.21, 0.1))
    ax.set_xticklabels([f"{x * 100:.0f}" for x in np.arange(-0.2, 0.21, 0.1)], fontsize=7.2)
    ax.set_title(title, fontsize=8.8)
    ax.grid(axis="x", color="#E0E0E0", linewidth=0.6)


plot_diff(ax1, fmp, BLUE, "o", "A. Pooled main sample\n183 paired country-years, 25 countries")
plot_diff(ax2, fm24, ORANGE, "D", "B. 2024\n16 paired country-years")
ax1.set_yticks(ypos)
ax1.set_yticklabels([f"{c} {names[c]}" for c in order], fontsize=7.2)
ax1.set_ylim(-0.6, len(order) - 0.4)
ax2.tick_params(axis="y", labelleft=False)
fig.text(0.5, 0.085, "FAT − D_GE4 difference in share (percentage points)",
         ha="center", va="bottom", fontsize=8.6)
fig.text(0.5, 0.010,
         "Points are median paired differences; bars are country-cluster bootstrap 95% CIs "
         "(2,000 resamples, seed 20261223). Panel B CMI40 is the pre-specified primary outcome P1.",
         ha="center", va="bottom", fontsize=6.0, color="#555555")
fig.subplots_adjust(bottom=0.16, top=0.88)
save(fig, "Figure4", {
    "kind": "paired_difference_by_category",
    "denominator": "reported total (TOTAL, tshare_*)",
    "data": "results_v02_revision.json (fat_minus_ge4_total.pooled, fat_minus_ge4_total.y2024)",
    "pooled": {c: fmp[c] for c in order},
    "y2024": {c: fm24[c] for c in order},
    "order": order,
})

# ---------- captions & sources ----------
caps = """# Figure captions (Manuscript_draft_v0.2.md)

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_ph3_08 country-years for 31 countries, 2014–2024 (341 potential country-years), 335 country-years with a D_GE4 total and 335 with a FAT total, 318 valid D_GE4 and 316 valid FAT country-years, main-sample selection (residual share ≤ 0.20 and no break-in-series flag; FAT additionally ≥ 20 fatal accidents), and the 2024 main samples (26 countries for D_GE4; 19 countries for FAT).
- **Figure 2.** Annual median contact-mode share with interquartile range and number of countries, 2014–2024, main sample (reported total denominator): D_GE4 impact with a stationary object (CMI30) and struck by a moving object (CMI40), and FAT impact with a stationary object (CMI30) and struck by a moving object (CMI40); 2020 is shown separately.
- **Figure 3.** Country-specific contact-mode share in 2024 (reported total denominator): D_GE4 impact with a stationary object (CMI30) for the 26 main-sample countries and FAT being struck by a moving object (CMI40) for the 19 main-sample countries, ordered by the country-specific share.
- **Figure 4.** Within-country-year difference between FAT and D_GE4 contact-mode shares (FAT minus D_GE4), pooled main sample and 2024, by contact-mode category (reported total denominator).
"""
(OUT / "figure_captions.md").write_text(caps, encoding="utf-8")
sources["captions_file"] = "figure_captions.md"
sources["asserts"] = {
    "panel_rows": int(len(panel)),
    "valid_ge4": int(panel["valid_ge4"].sum()),
    "valid_fat": int(panel["valid_fat"].sum()),
    "main_ge4": int(panel["main_ge4"].sum()),
    "main_fat": int(panel["main_fat"].sum()),
    "flag_b_country_years": int(panel["flag_b"].sum()),
    "main_ge4_2024": 26,
    "main_fat_2024": 19,
    "d_ge4_cmi30_2024_median_total": 0.3073,
    "fat_cmi40_2024_median_total": 0.25,
    "paired_2024_n": 16,
    "paired_pooled_n": 183,
    "paired_pooled_cmi40_diff_total": 0.1367,
    "paired_2024_cmi40_diff_total": 0.1324,
}
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------- console check ----------
print("Figure1 nodes:", sources["Figure1"]["nodes"])
print("Figure2 n:", g4a["n"], fata["n"])
print("Figure2 ylim:", ymin, ymax)
print("Figure3 A median/min/max:", med5, d3.iloc[0]["geo"], d3.iloc[-1]["geo"])
print("Figure3 B median/min/max:", med7, f3.iloc[0]["geo"], f3.iloc[-1]["geo"])
print("Figure4 pooled CMI40/CMI50/CMI70:", fmp["CMI40"]["diff_median"],
      fmp["CMI50"]["diff_median"], fmp["CMI70"]["diff_median"])
print("ALL ASSERTIONS PASSED")
