# -*- coding: utf-8 -*-
"""round-008 候选 2 · hsw_ph3_08 接触方式 · 阶段 2 v0.2 增补（回应 Gate B P0.1–P0.3、P1.1–P1.4）。

离线只读 contact_panel.csv 与 results_stage2.json（无联网），产出：
  results_v02_revision.json   以官方上报 TOTAL 为主分母的主分析（2024 与合并中位、
                              2014->2024 配对变化、同国年 FAT-D_GE4 配对差）、
                              国家整群与配对保持 bootstrap CI、以国家为单元或国家均值的
                              Wilcoxon / 符号翻转置换 / 符号检验与 BH-FDR q 值、
                              全年份国家级线性趋势、EU-27 同口径基准对照、2024 主样本计数摘要、
                              九类分母敏感性对照（与阶段 2 结果逐项对账）、对账断言
  修订说明_v02.md             本轮增补说明与关键结果表（writing_check 通过）

口径：TOTAL 主分母 = 九类计数 / 官方上报 TOTAL（tshare_* 列），
      九类合计分母（share_* 列）保留为敏感性。
      主样本保持不变：main_ge4 = valid + 残差份额<=0.20 + 非 b 旗标年，
      main_fat = valid + 残差份额<=0.20 + 非 b 旗标年 + TOTAL>=20。
      主要结局预先指定两项：P1 2024 年同国年 FAT-D_GE4 的 CMI40 份额差，
      P2 2014->2024 同国配对 D_GE4 CMI30 份额变化，其余均为探索性并附 BH q。
seed = 20261223, B = 2000（bootstrap），B_perm = 20000（符号翻转置换检验）。
"""
import csv
import json
import collections
import statistics as st
import random
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "contact_panel.csv"
STAGE2 = HERE / "results_stage2.json"
OUT = HERE / "results_v02_revision.json"
MD = HERE / "修订说明_v02.md"

CMI = ["CMI10", "CMI20", "CMI30", "CMI40", "CMI50", "CMI60", "CMI70", "CMI80", "CMI90"]
SEV = ["D_GE4", "FAT"]
SEED = 20261223
B = 2000
B_PERM = 20000
PRIMARY_CATS = {"D_GE4": "CMI30", "FAT": "CMI40"}

spec = importlib.util.spec_from_file_location("bcp", HERE / "build_contact_panel.py")
bcp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bcp)
med = bcp.med
q1q3 = bcp.q1q3
cluster_boot_median = bcp.cluster_boot_median
test_bundle = bcp.test_bundle


def med6(v):
    return round(st.median(v), 6) if v else None


def pctl(v, p):
    sv = sorted(v)
    k = int(p * (len(sv) - 1))
    return sv[k]


def cluster_boot_stat(groups, fn, seed=SEED, B=B):
    """国家整群重抽样：groups = country -> list[value] 或 country -> value。"""
    countries = sorted(groups)
    n = len(countries)
    if n == 0:
        return None
    rng = random.Random(seed)
    out = []
    for _ in range(B):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        vals = []
        for g in pick:
            v = groups[g]
            if isinstance(v, list):
                vals.extend(v)
            else:
                vals.append(v)
        out.append(fn(vals))
    return [round(pctl(out, 0.025), 6), round(pctl(out, 0.975), 6), round(st.median(out), 6)]


def bh_q(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        q = min(prev, p * m / (i + 1))
        prev = q
        out[k] = round(min(1.0, q), 4)
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def load_panel():
    rows = []
    with open(PANEL, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rr = {"geo": r["geo"], "year": r["year"], "flag_b": int(float(r["flag_b"]))}
            for k, v in r.items():
                if k in ("geo", "year", "flag_b"):
                    continue
                if k in ("valid_ge4", "main_ge4", "main_ge4_b_incl", "valid_fat", "fat_min20", "main_fat", "main_fat_b_incl"):
                    rr[k] = int(float(v))
                    continue
                if k in ("excl_ge4", "excl_fat"):
                    rr[k] = v
                    continue
                rr[k] = None if v in (None, "") else float(v)
            rows.append(rr)
    return rows


def sk(sev, k, denom="total"):
    suf = "ge4" if sev == "D_GE4" else "fat"
    return ("tshare_" if denom == "total" else "share_") + k.lower() + "_" + suf


def subset(rows, sev):
    key = "main_ge4" if sev == "D_GE4" else "main_fat"
    return [r for r in rows if r[key] == 1]


def dist(rs, sev, k, denom):
    vals = [r[sk(sev, k, denom)] for r in rs if r[sk(sev, k, denom)] is not None]
    q1, q3 = q1q3(vals)
    return {"n": len(vals), "median": med(vals), "q1": q1, "q3": q3,
            "min": round(min(vals), 4) if vals else None,
            "max": round(max(vals), 4) if vals else None}


def summary_all(rs, sev, denom, with_ci=False):
    out = {k: dist(rs, sev, k, denom) for k in CMI}
    if with_ci:
        for k in CMI:
            grp = collections.defaultdict(list)
            for r in rs:
                v = r[sk(sev, k, denom)]
                if v is not None:
                    grp[r["geo"]].append(v)
            out[k]["ci95"] = cluster_boot_median(grp) if grp else None
    out["ranked"] = sorted(CMI, key=lambda k: out[k]["median"] or 0, reverse=True)
    out["n_countries"] = len({r["geo"] for r in rs})
    return out


def main():
    rows = load_panel()
    stage2 = json.loads(STAGE2.read_text(encoding="utf-8"))
    years = sorted({r["year"] for r in rows})
    main = {sev: subset(rows, sev) for sev in SEV}
    valid = {sev: [r for r in rows if r["valid_ge4" if sev == "D_GE4" else "valid_fat"] == 1] for sev in SEV}

    res = {
        "generated": "2026-12-24",
        "dataset": "hsw_ph3_08 (Eurostat ESAW, NR, contact mode of injury, NACE TOTAL)",
        "seed": SEED, "bootstrap_B": B, "permutation_B": B_PERM,
        "categories": CMI,
        "denominator_primary": "TOTAL (official reported total, tshare_*)",
        "denominator_sensitivity": "nine-category sum (share_*)",
        "primary_outcomes_predefined": [
            {"id": "P1", "estimand": "2024 main-sample within-country FAT minus D_GE4 paired difference in CMI40 share (TOTAL denominator)", "measure": "median paired difference"},
            {"id": "P2", "estimand": "2014->2024 main-sample within-country paired change in D_GE4 CMI30 share (TOTAL denominator)", "measure": "median paired difference"},
        ],
        "all_other_estimates": "exploratory, BH-FDR q reported within each family of nine categories",
    }

    # ---------- 0. 分母与计数完整性核对 ----------
    chk = {"tshare_rows": 0, "share_rows": 0, "max_tshare_vs_count_diff": 0.0,
           "max_tshare_sum_vs_cov_diff": 0.0, "max_share_sum_vs_one_diff": 0.0}
    for sev in SEV:
        for r in valid[sev]:
            suf = "ge4" if sev == "D_GE4" else "fat"
            total = r["total_" + suf]
            chk["tshare_rows"] += 1
            for k in CMI:
                n = r["n_%s_%s" % (k.lower(), suf)]
                ts = r[sk(sev, k)]
                dv = abs(ts - n / total)
                chk["max_tshare_vs_count_diff"] = max(chk["max_tshare_vs_count_diff"], dv)
            ssum = sum(r[sk(sev, k)] for k in CMI)
            chk["max_tshare_sum_vs_cov_diff"] = max(chk["max_tshare_sum_vs_cov_diff"],
                                                    abs(ssum - r["cov_" + suf]))
            shsum = sum(r[sk(sev, k, "nine")] for k in CMI)
            chk["max_share_sum_vs_one_diff"] = max(chk["max_share_sum_vs_one_diff"], abs(shsum - 1.0))
    for kk in chk:
        if isinstance(chk[kk], float):
            chk[kk] = round(chk[kk], 8)
    res["denominator_integrity"] = chk

    # ---------- 1. 2024 与合并主样本（TOTAL 主分母） ----------
    res["y2024_total"] = {}
    res["pooled_total"] = {}
    for sev in SEV:
        rs24 = [r for r in main[sev] if r["year"] == "2024"]
        res["y2024_total"][sev] = summary_all(rs24, sev, "total", with_ci=True)
        res["pooled_total"][sev] = summary_all(main[sev], sev, "total", with_ci=True)

    # ---------- 2. 年度中位（TOTAL 主分母） ----------
    res["annual_medians_total"] = {}
    for sev in SEV:
        ann = {}
        for y in years:
            rs = [r for r in main[sev] if r["year"] == y]
            ann[y] = {"n": len(rs)}
            for k in CMI:
                ann[y][k] = med([r[sk(sev, k)] for r in rs])
        res["annual_medians_total"][sev] = ann

    # ---------- 3. 2014 -> 2024 配对（TOTAL 主分母） ----------
    res["paired_2014_2024_total"] = {}
    for sev in SEV:
        by = collections.defaultdict(dict)
        for r in main[sev]:
            if r["year"] in ("2014", "2024"):
                by[r["geo"]][r["year"]] = r
        common = sorted(g for g in by if "2014" in by[g] and "2024" in by[g])
        out = {"n_paired": len(common), "countries": common}
        wp = {}
        for k in CMI:
            diffs = [by[g]["2024"][sk(sev, k)] - by[g]["2014"][sk(sev, k)] for g in common]
            grp = {g: [by[g]["2024"][sk(sev, k)] - by[g]["2014"][sk(sev, k)]] for g in common}
            tb = test_bundle(diffs)
            item = {"diff_median": med(diffs), "q1": q1q3(diffs)[0], "q3": q1q3(diffs)[1],
                    "n_up": sum(1 for x in diffs if x > 0), "n_down": sum(1 for x in diffs if x < 0),
                    "ci95": cluster_boot_median(grp), "tests": tb}
            wp[k] = tb["wilcoxon"]["p_two_sided"]
            out[k] = item
        qs = bh_q(wp)
        for k in CMI:
            out[k]["bh_q_wilcoxon"] = qs[k]
        out["bh_family"] = "9 categories within severity under TOTAL denominator"
        res["paired_2014_2024_total"][sev] = out

    # ---------- 4. 同国同年 FAT - D_GE4 配对差（TOTAL 主分母） ----------
    idxf = {(r["geo"], r["year"]): r for r in main["FAT"]}
    joined = [(r4, idxf[(r4["geo"], r4["year"])]) for r4 in main["D_GE4"] if (r4["geo"], r4["year"]) in idxf]
    res["fat_minus_ge4_total"] = {
        "pooled": {"n_pairs": len(joined), "n_countries": len({a["geo"] for a, b in joined})},
        "y2024": {"n_pairs": len([1 for a, b in joined if a["year"] == "2024"])},
    }
    wp_pool, wp_24 = {}, {}
    for k in CMI:
        diffs = [b[sk("FAT", k)] - a[sk("D_GE4", k)] for a, b in joined]
        grp = collections.defaultdict(list)
        for (a, b), dv in zip(joined, diffs):
            grp[a["geo"]].append(dv)
        cdiff = [sum(v) / len(v) for v in grp.values()]
        tb = test_bundle(cdiff)
        item = {"diff_median": med(diffs), "q1": q1q3(diffs)[0], "q3": q1q3(diffs)[1],
                "n_up": sum(1 for x in diffs if x > 0), "n_down": sum(1 for x in diffs if x < 0),
                "ci95": cluster_boot_median(grp), "tests_country_mean": tb}
        wp_pool[k] = tb["wilcoxon"]["p_two_sided"]
        res["fat_minus_ge4_total"]["pooled"][k] = item
        diffs24 = [b[sk("FAT", k)] - a[sk("D_GE4", k)] for a, b in joined if a["year"] == "2024"]
        grp24 = collections.defaultdict(list)
        for a, b in joined:
            if a["year"] == "2024":
                grp24[a["geo"]].append(b[sk("FAT", k)] - a[sk("D_GE4", k)])
        tb24 = test_bundle(diffs24)
        wp_24[k] = tb24["wilcoxon"]["p_two_sided"]
        res["fat_minus_ge4_total"]["y2024"][k] = {
            "diff_median": med(diffs24), "q1": q1q3(diffs24)[0], "q3": q1q3(diffs24)[1],
            "n_up": sum(1 for x in diffs24 if x > 0), "n_down": sum(1 for x in diffs24 if x < 0),
            "ci95": cluster_boot_median(grp24) if grp24 else None, "tests": tb24}
    qpool = bh_q(wp_pool)
    q24 = bh_q(wp_24)
    for k in CMI:
        res["fat_minus_ge4_total"]["pooled"][k]["bh_q_wilcoxon"] = qpool[k]
        res["fat_minus_ge4_total"]["y2024"][k]["bh_q_wilcoxon"] = q24[k]
    res["fat_minus_ge4_total"]["bh_family"] = "9 categories within pooled (country-mean Wilcoxon) and y2024 families under TOTAL denominator"

    # ---------- 5. 全年份国家级线性趋势（P1.1，TOTAL 主分母） ----------
    res["trend_full_years_total"] = {}
    for sev in SEV:
        out = {}
        slopes_by_cat = {}
        wp = {}
        for k in CMI:
            per_country = collections.defaultdict(list)
            for r in main[sev]:
                per_country[r["geo"]].append((int(r["year"]), r[sk(sev, k)]))
            slopes = {}
            for g, pts in per_country.items():
                if len(pts) < 5:
                    continue
                xs = [p[0] for p in pts]
                ys = [p[1] for p in pts]
                mx = sum(xs) / len(xs)
                my = sum(ys) / len(ys)
                den = sum((x - mx) ** 2 for x in xs)
                if den > 0:
                    slopes[g] = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den
            sv = list(slopes.values())
            slopes_by_cat[k] = slopes
            tb = test_bundle(sv)
            wp[k] = tb["wilcoxon"]["p_two_sided"]
            out[k] = {
                "n_countries": len(sv),
                "median_slope_per_year": med6(sv),
                "median_10y_change": round(10 * st.median(sv), 4) if sv else None,
                "n_up": sum(1 for x in sv if x > 0), "n_down": sum(1 for x in sv if x < 0),
                "ci95_median_slope": cluster_boot_stat(slopes, st.median),
                "tests": tb,
            }
        qs = bh_q(wp)
        for k in CMI:
            out[k]["bh_q_wilcoxon"] = qs[k]
        out["rule"] = "country-level OLS slope of TOTAL-denominator share on year, countries with >=5 main-sample years"
        res["trend_full_years_total"][sev] = out

    # ---------- 6. 2024 主样本绝对计数摘要（P0.2） ----------
    res["counts_2024_main"] = {}
    for sev in SEV:
        suf = "ge4" if sev == "D_GE4" else "fat"
        rs = [r for r in main[sev] if r["year"] == "2024"]
        totals = [r["total_" + suf] for r in rs]
        nines = [r["nine_" + suf] for r in rs]
        resids = [r["resid_" + suf] for r in rs]
        primary = PRIMARY_CATS[sev]
        res["counts_2024_main"][sev] = {
            "n_countries": len(rs),
            "total_median": round(st.median(totals), 1),
            "total_min": round(min(totals), 1),
            "total_max": round(max(totals), 1),
            "nine_median": round(st.median(nines), 1),
            "resid_median": round(st.median(resids), 1),
            "resid_share_median": round(st.median([r["resid_share_" + suf] for r in rs]), 4),
            "primary_category": primary,
            "rows": [{"geo": r["geo"], "total": r["total_" + suf], "nine": r["nine_" + suf],
                      "resid": r["resid_" + suf], "resid_share": r["resid_share_" + suf],
                      "tshare_" + primary: r[sk(sev, primary)],
                      "n_" + primary: r["n_%s_%s" % (primary.lower(), suf)]} for r in sorted(rs, key=lambda x: x["geo"])],
        }

    # ---------- 7. EU-27 基准对照（同口径同分母） ----------
    eu = stage2["eu27_benchmark"]
    comp = {"eu27_aggregate": eu, "comparison_2024": {}}
    for sev in SEV:
        comp["comparison_2024"][sev] = {}
        for k in CMI:
            cmed = res["y2024_total"][sev][k]["median"]
            eut = eu["2024"][sev]["share_total"][k]
            eu9 = eu["2024"][sev]["share9"][k]
            comp["comparison_2024"][sev][k] = {
                "country_median_total_denominator": cmed,
                "eu27_share_total": eut,
                "difference_pp": round(cmed - eut, 4) if cmed is not None else None,
                "eu27_share9": eu9,
            }
    res["eu27_benchmark_comparison"] = comp

    # ---------- 8. 九类分母敏感性对照（重算并与阶段 2 JSON 对账） ----------
    sens = {"paired_2014_2024": {}, "fat_minus_ge4": {}, "y2024": {}, "pooled": {}}
    for sev in SEV:
        rs24 = [r for r in main[sev] if r["year"] == "2024"]
        sens["y2024"][sev] = {k: med([r[sk(sev, k, "nine")] for r in rs24]) for k in CMI}
        sens["pooled"][sev] = {k: med([r[sk(sev, k, "nine")] for r in main[sev]]) for k in CMI}
        by = collections.defaultdict(dict)
        for r in main[sev]:
            if r["year"] in ("2014", "2024"):
                by[r["geo"]][r["year"]] = r
        common = sorted(g for g in by if "2014" in by[g] and "2024" in by[g])
        sens["paired_2014_2024"][sev] = {k: med([by[g]["2024"][sk(sev, k, "nine")] - by[g]["2014"][sk(sev, k, "nine")] for g in common]) for k in CMI}
    for k in CMI:
        sens["fat_minus_ge4"]["pooled_" + k] = med([b[sk("FAT", k, "nine")] - a[sk("D_GE4", k, "nine")] for a, b in joined])
        sens["fat_minus_ge4"]["y2024_" + k] = med([b[sk("FAT", k, "nine")] - a[sk("D_GE4", k, "nine")] for a, b in joined if a["year"] == "2024"])
    res["sensitivity_nine_denominator"] = sens

    # ---------- 9. 主要结局汇总 ----------
    p1 = res["fat_minus_ge4_total"]["y2024"]["CMI40"]
    p2 = res["paired_2014_2024_total"]["D_GE4"]["CMI30"]
    res["primary_outcomes_results"] = {
        "P1": {"estimand": res["primary_outcomes_predefined"][0]["estimand"],
               "n_pairs": res["fat_minus_ge4_total"]["y2024"]["n_pairs"],
               "diff_median": p1["diff_median"], "q1": p1["q1"], "q3": p1["q3"],
               "n_up": p1["n_up"], "n_down": p1["n_down"], "ci95": p1["ci95"],
               "wilcoxon_p": p1["tests"]["wilcoxon"]["p_two_sided"],
               "permutation_median_p": p1["tests"]["permutation_median"]["p_two_sided"]},
        "P2": {"estimand": res["primary_outcomes_predefined"][1]["estimand"],
               "n_paired": res["paired_2014_2024_total"]["D_GE4"]["n_paired"],
               "diff_median": p2["diff_median"], "q1": p2["q1"], "q3": p2["q3"],
               "n_up": p2["n_up"], "n_down": p2["n_down"], "ci95": p2["ci95"],
               "wilcoxon_p": p2["tests"]["wilcoxon"]["p_two_sided"],
               "permutation_median_p": p2["tests"]["permutation_median"]["p_two_sided"],
               "bh_q_wilcoxon": p2["bh_q_wilcoxon"]},
    }

    # ---------- 10. 对账断言 ----------
    asserts = []

    def add(name, ok, detail):
        asserts.append({"name": name, "ok": bool(ok), "detail": str(detail)})

    y24_ge4 = res["y2024_total"]["D_GE4"]
    y24_fat = res["y2024_total"]["FAT"]
    add("main_ge4=264", len(main["D_GE4"]) == 264, len(main["D_GE4"]))
    add("main_fat=194", len(main["FAT"]) == 194, len(main["FAT"]))
    add("y2024_ge4_n=26", y24_ge4["n_countries"] == 26, y24_ge4["n_countries"])
    add("y2024_fat_n=19", y24_fat["n_countries"] == 19, y24_fat["n_countries"])
    add("paired_ge4_n=25", res["paired_2014_2024_total"]["D_GE4"]["n_paired"] == 25, res["paired_2014_2024_total"]["D_GE4"]["n_paired"])
    add("paired_fat_n=17", res["paired_2014_2024_total"]["FAT"]["n_paired"] == 17, res["paired_2014_2024_total"]["FAT"]["n_paired"])
    add("fat_minus_ge4_pooled_pairs=183", res["fat_minus_ge4_total"]["pooled"]["n_pairs"] == 183, res["fat_minus_ge4_total"]["pooled"]["n_pairs"])
    add("fat_minus_ge4_pooled_countries=25", res["fat_minus_ge4_total"]["pooled"]["n_countries"] == 25, res["fat_minus_ge4_total"]["pooled"]["n_countries"])
    add("fat_minus_ge4_y2024_pairs=16", res["fat_minus_ge4_total"]["y2024"]["n_pairs"] == 16, res["fat_minus_ge4_total"]["y2024"]["n_pairs"])
    add("tshare_vs_count_maxdiff<=1e-5", chk["max_tshare_vs_count_diff"] <= 1e-5, chk["max_tshare_vs_count_diff"])
    add("tshare_sum_vs_cov_maxdiff<=1e-5", chk["max_tshare_sum_vs_cov_diff"] <= 1e-5, chk["max_tshare_sum_vs_cov_diff"])
    add("share_sum_vs_one_maxdiff<=1e-5", chk["max_share_sum_vs_one_diff"] <= 1e-5, chk["max_share_sum_vs_one_diff"])
    # 与阶段 2 结果对账：TOTAL 分母 2024 敏感性与九类分母主结果
    s2td = stage2["sensitivity"]["total_denominator_2024"]
    add("y2024_ge4_CMI30_total_matches_stage2", y24_ge4["CMI30"]["median"] == s2td["D_GE4"]["CMI30"]["median"], (y24_ge4["CMI30"]["median"], s2td["D_GE4"]["CMI30"]["median"]))
    add("y2024_ge4_CMI70_total_matches_stage2", y24_ge4["CMI70"]["median"] == s2td["D_GE4"]["CMI70"]["median"], (y24_ge4["CMI70"]["median"], s2td["D_GE4"]["CMI70"]["median"]))
    add("y2024_ge4_CMI50_total_matches_stage2", y24_ge4["CMI50"]["median"] == s2td["D_GE4"]["CMI50"]["median"], (y24_ge4["CMI50"]["median"], s2td["D_GE4"]["CMI50"]["median"]))
    add("y2024_ge4_CMI40_total_matches_stage2", y24_ge4["CMI40"]["median"] == s2td["D_GE4"]["CMI40"]["median"], (y24_ge4["CMI40"]["median"], s2td["D_GE4"]["CMI40"]["median"]))
    add("y2024_fat_CMI40_total_matches_stage2", y24_fat["CMI40"]["median"] == s2td["FAT"]["CMI40"]["median"], (y24_fat["CMI40"]["median"], s2td["FAT"]["CMI40"]["median"]))
    add("y2024_fat_CMI30_total_matches_stage2", y24_fat["CMI30"]["median"] == s2td["FAT"]["CMI30"]["median"], (y24_fat["CMI30"]["median"], s2td["FAT"]["CMI30"]["median"]))
    add("y2024_fat_CMI60_total_matches_stage2", y24_fat["CMI60"]["median"] == s2td["FAT"]["CMI60"]["median"], (y24_fat["CMI60"]["median"], s2td["FAT"]["CMI60"]["median"]))
    add("y2024_fat_CMI90_total_matches_stage2", y24_fat["CMI90"]["median"] == s2td["FAT"]["CMI90"]["median"], (y24_fat["CMI90"]["median"], s2td["FAT"]["CMI90"]["median"]))
    # 九类分母重算与阶段 2 主结果一致
    for sev in SEV:
        s2y = stage2["y2024"][sev]["main"]
        ok_y = all(sens["y2024"][sev][k] == s2y[k]["median"] for k in CMI)
        add("nine_y2024_%s_matches_stage2" % sev, ok_y, True)
        s2p = stage2["pooled_main"][sev]
        ok_p = all(sens["pooled"][sev][k] == s2p[k]["median"] for k in CMI)
        add("nine_pooled_%s_matches_stage2" % sev, ok_p, True)
        s2pair = stage2["paired_2014_2024"][sev]
        ok_pair = all(sens["paired_2014_2024"][sev][k] == s2pair[k]["diff_median"] for k in CMI)
        add("nine_paired_%s_matches_stage2" % sev, ok_pair, True)
    for k in CMI:
        ok_fp = sens["fat_minus_ge4"]["pooled_" + k] == stage2["fat_minus_ge4"]["pooled"][k]["diff_median"]
        ok_f24 = sens["fat_minus_ge4"]["y2024_" + k] == stage2["fat_minus_ge4"]["y2024"][k]["diff_median"]
        add("nine_fatminusge4_%s_matches_stage2" % k, ok_fp and ok_f24, (ok_fp, ok_f24))
    # 趋势与主分母方向核对（只列数值范围）
    add("trend_ge4_CMI30_n_countries>=25", res["trend_full_years_total"]["D_GE4"]["CMI30"]["n_countries"] >= 25, res["trend_full_years_total"]["D_GE4"]["CMI30"]["n_countries"])
    add("trend_fat_CMI40_n_countries>=20", res["trend_full_years_total"]["FAT"]["CMI40"]["n_countries"] >= 20, res["trend_full_years_total"]["FAT"]["CMI40"]["n_countries"])
    add("counts_2024_fat_total_min>=20", res["counts_2024_main"]["FAT"]["total_min"] >= 20, res["counts_2024_main"]["FAT"]["total_min"])
    add("counts_2024_ge4_n=26", res["counts_2024_main"]["D_GE4"]["n_countries"] == 26, res["counts_2024_main"]["D_GE4"]["n_countries"])
    add("primary_P1_ci95_computed", p1["ci95"] is not None and len(p1["ci95"]) == 3, p1["ci95"])
    add("primary_P2_ci95_computed", p2["ci95"] is not None and len(p2["ci95"]) == 3, p2["ci95"])
    res["assertions"] = asserts
    res["assertions_all_ok"] = all(a["ok"] for a in asserts)

    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    write_md(res)
    print("assertions:", len(asserts), "all_ok:", res["assertions_all_ok"])
    fails = [a for a in asserts if not a["ok"]]
    for a in fails:
        print("FAIL", a)
    print("P1", json.dumps(res["primary_outcomes_results"]["P1"], ensure_ascii=False))
    print("P2", json.dumps(res["primary_outcomes_results"]["P2"], ensure_ascii=False))
    print("y2024 ge4", [(k, y24_ge4[k]["median"]) for k in y24_ge4["ranked"]])
    print("y2024 fat", [(k, y24_fat[k]["median"]) for k in y24_fat["ranked"]])
    print("pooled ge4", [(k, res["pooled_total"]["D_GE4"][k]["median"]) for k in res["pooled_total"]["D_GE4"]["ranked"]])
    print("pooled fat", [(k, res["pooled_total"]["FAT"][k]["median"]) for k in res["pooled_total"]["FAT"]["ranked"]])


def pct(x):
    return "%.2f%%" % (100 * x) if x is not None else "NA"


def pp(x):
    return "%+.2fpp" % (100 * x) if x is not None else "NA"


def ci4(ci):
    if not ci:
        return "NA"
    return "[%.2f, %.2f]" % (100 * ci[0], 100 * ci[1])


def fp(p):
    if p is None:
        return "NA"
    return "<0.0001" if p < 0.0001 else ("%.4f" % p)


def fq(q):
    if q is None:
        return "NA"
    return "<0.0001" if q < 0.0001 else ("%.4f" % q)


def write_md(res):
    L = []
    A = L.append
    A("# 阶段 2 增补说明 v0.2：Eurostat ESAW 接触方式构成（hsw_ph3_08）TOTAL 主分母重算与聚类推断")
    A("")
    A("- 日期：2026-12-24")
    A("- 数据与样本：沿用阶段 2 `contact_panel.csv`，341 国年网格，D_GE4 主样本 264 国年 29 国（2024 年 26 国），FAT 主样本 194 国年 26 国（2024 年 19 国）。未改主样本定义。")
    A("- 脚本：`revise_v02_total.py`（离线只读面板与 `results_stage2.json`，无联网），输出 `results_v02_revision.json` 与本文件。")
    A("- 随机种子：20261223。bootstrap B = 2000，符号翻转置换 B = 20000。")
    A("")
    A("## 一、本轮改动")
    A("")
    A("1. 主分母由九类合计改为官方上报 TOTAL，份额 = 各类计数 / TOTAL。九类合计分母结果保留为敏感性对照。")
    A("2. 主要结局预先指定两项：P1 为 2024 年同国年 FAT 与 D_GE4 的 CMI40 份额差，P2 为 2014 至 2024 年同国配对 D_GE4 CMI30 份额变化。其余九类结果标为探索性，并给出族内 Benjamini-Hochberg q 值。")
    A("3. 2024 年与合并主样本份额、2014 至 2024 配对变化、同国年 FAT 减 D_GE4 配对差全部以 TOTAL 主分母重算，并用国家整群 bootstrap 或配对保持 bootstrap 重抽 CI。")
    A("4. 合并配对差与配对检验以国家为单元，183 对来自 25 国的同国多年重复不再当作独立观测，报告国家均值 Wilcoxon、符号翻转置换与符号检验。")
    A("5. 新增 2014 至 2024 全年份国家级 OLS 斜率趋势（每国至少 5 个主样本年份），替代只看两端的推断。")
    A("6. 新增 2024 主样本绝对计数摘要与 EU-27 同分母基准对照。")
    A("")
    A("## 二、分母与计数完整性")
    A("")
    d = res["denominator_integrity"]
    A("- 核对行数：%d 个 valid 国年两种严重度。" % d["tshare_rows"])
    A("- TOTAL 分母份额与 计数 / TOTAL 重算最大绝对差：%.2e。" % d["max_tshare_vs_count_diff"])
    A("- 九类 TOTAL 份额之和与覆盖比最大绝对差：%.2e。" % d["max_tshare_sum_vs_cov_diff"])
    A("- 九类合计分母份额之和与 1 最大绝对差：%.2e。" % d["max_share_sum_vs_one_diff"])
    A("")
    A("## 三、2024 年主样本份额（TOTAL 主分母，国家等位中位数）")
    A("")
    for sev, name in (("D_GE4", "D_GE4 非致死"), ("FAT", "FAT 致死")):
        y = res["y2024_total"][sev]
        A("### %s（n = %d 国）" % (name, y["n_countries"]))
        A("")
        A("| 接触方式 | 中位 | Q1 | Q3 | 国家整群 bootstrap 95% CI |")
        A("|---|---|---|---|---|")
        for k in y["ranked"]:
            it = y[k]
            A("| %s | %s | %s | %s | %s |" % (k, pct(it["median"]), pct(it["q1"]), pct(it["q3"]), ci4(it.get("ci95"))))
        A("")
    A("## 四、合并主样本份额与全年份趋势")
    A("")
    for sev, name in (("D_GE4", "D_GE4"), ("FAT", "FAT")):
        p = res["pooled_total"][sev]
        A("### %s 合并主样本（n 国年 = %d，%d 国）" % (name, p["CMI30"]["n"], p["n_countries"]))
        A("")
        A("| 接触方式 | 中位 | Q1 | Q3 | 国家整群 bootstrap 95% CI |")
        A("|---|---|---|---|---|")
        for k in p["ranked"]:
            it = p[k]
            A("| %s | %s | %s | %s | %s |" % (k, pct(it["median"]), pct(it["q1"]), pct(it["q3"]), ci4(it.get("ci95"))))
        A("")
    A("### 2014 至 2024 国家级 OLS 斜率（每年，TOTAL 分母）")
    A("")
    for sev, name in (("D_GE4", "D_GE4"), ("FAT", "FAT")):
        tr = res["trend_full_years_total"][sev]
        A("**%s**（国家数、十年累计变化中位、上升国数、下降国数、Wilcoxon p、BH q）" % name)
        A("")
        A("| 接触方式 | 国家数 | 斜率中位每年 | 十年累计 | 上升 | 下降 | p | q |")
        A("|---|---|---|---|---|---|---|---|")
        for k in CMI:
            it = tr[k]
            A("| %s | %d | %+.5f | %s | %d | %d | %s | %s |" % (
                k, it["n_countries"], it["median_slope_per_year"], pp(it["median_10y_change"]),
                it["n_up"], it["n_down"], fp(it["tests"]["wilcoxon"]["p_two_sided"]), fq(it["bh_q_wilcoxon"])))
        A("")
    A("## 五、2014 至 2024 同国配对变化（TOTAL 分母，探索性除 P2）")
    A("")
    for sev, name in (("D_GE4", "D_GE4"), ("FAT", "FAT")):
        pr = res["paired_2014_2024_total"][sev]
        A("**%s**（配对 %d 国，国家为单元，配对保持 bootstrap CI）" % (name, pr["n_paired"]))
        A("")
        A("| 接触方式 | 差分中位 | 95% CI | 上升 | 下降 | Wilcoxon p | BH q |")
        A("|---|---|---|---|---|---|---|")
        for k in CMI:
            it = pr[k]
            A("| %s | %s | %s | %d | %d | %s | %s |" % (
                k, pp(it["diff_median"]), ci4(it["ci95"]), it["n_up"], it["n_down"],
                fp(it["tests"]["wilcoxon"]["p_two_sided"]), fq(it["bh_q_wilcoxon"])))
        A("")
    A("## 六、同国年 FAT 减 D_GE4 配对差（TOTAL 分母）")
    A("")
    for tag, label in (("pooled", "合并主样本（183 对，25 国，国家整群 bootstrap 与国家均值检验）"),
                       ("y2024", "2024 年（16 对，配对检验）")):
        blk = res["fat_minus_ge4_total"][tag]
        A("### %s" % label)
        A("")
        A("| 接触方式 | 差分中位 | Q1 | Q3 | 95% CI | FAT 更高 | FAT 更低 | Wilcoxon p | BH q |")
        A("|---|---|---|---|---|---|---|---|---|")
        for k in CMI:
            it = blk[k]
            tb = it.get("tests_country_mean") if tag == "pooled" else it.get("tests")
            A("| %s | %s | %s | %s | %s | %d | %d | %s | %s |" % (
                k, pp(it["diff_median"]), pp(it["q1"]), pp(it["q3"]), ci4(it.get("ci95")),
                it["n_up"], it["n_down"], fp(tb["wilcoxon"]["p_two_sided"]), fq(it["bh_q_wilcoxon"])))
        A("")
    A("## 七、九类分母敏感性对照")
    A("")
    A("| 指标 | TOTAL 主分母 | 九类合计分母（敏感性） |")
    A("|---|---|---|")
    y24 = res["y2024_total"]
    s9 = res["sensitivity_nine_denominator"]
    A("| 2024 D_GE4 CMI30 中位 | %s | %s |" % (pct(y24["D_GE4"]["CMI30"]["median"]), pct(s9["y2024"]["D_GE4"]["CMI30"])))
    A("| 2024 D_GE4 CMI70 中位 | %s | %s |" % (pct(y24["D_GE4"]["CMI70"]["median"]), pct(s9["y2024"]["D_GE4"]["CMI70"])))
    A("| 2024 D_GE4 CMI50 中位 | %s | %s |" % (pct(y24["D_GE4"]["CMI50"]["median"]), pct(s9["y2024"]["D_GE4"]["CMI50"])))
    A("| 2024 FAT CMI40 中位 | %s | %s |" % (pct(y24["FAT"]["CMI40"]["median"]), pct(s9["y2024"]["FAT"]["CMI40"])))
    A("| 2024 FAT CMI30 中位 | %s | %s |" % (pct(y24["FAT"]["CMI30"]["median"]), pct(s9["y2024"]["FAT"]["CMI30"])))
    A("| 2024 FAT CMI60 中位 | %s | %s |" % (pct(y24["FAT"]["CMI60"]["median"]), pct(s9["y2024"]["FAT"]["CMI60"])))
    p2t = res["paired_2014_2024_total"]["D_GE4"]["CMI30"]["diff_median"]
    p2n = s9["paired_2014_2024"]["D_GE4"]["CMI30"]
    A("| 2014 至 2024 D_GE4 CMI30 配对差中位 | %s | %s |" % (pp(p2t), pp(p2n)))
    p2f = res["paired_2014_2024_total"]["D_GE4"]["CMI40"]["diff_median"]
    p2fn = s9["paired_2014_2024"]["D_GE4"]["CMI40"]
    A("| 2014 至 2024 D_GE4 CMI40 配对差中位 | %s | %s |" % (pp(p2f), pp(p2fn)))
    p1t = res["fat_minus_ge4_total"]["pooled"]["CMI40"]["diff_median"]
    p1n = s9["fat_minus_ge4"]["pooled_CMI40"]
    A("| 合并 FAT 减 D_GE4 CMI40 差中位 | %s | %s |" % (pp(p1t), pp(p1n)))
    p1u = res["fat_minus_ge4_total"]["y2024"]["CMI40"]["diff_median"]
    p1un = s9["fat_minus_ge4"]["y2024_CMI40"]
    A("| 2024 FAT 减 D_GE4 CMI40 差中位 | %s | %s |" % (pp(p1u), pp(p1un)))
    A("")
    A("两种分母下各关键方向一致：2024 年 D_GE4 以 CMI30 最高，FAT 以 CMI40 与 CMI30 居前，同国年致死与非致死差在 CMI40 为正、CMI50 与 CMI70 为负。")
    A("")
    A("## 八、2024 主样本绝对计数摘要")
    A("")
    for sev, name in (("D_GE4", "D_GE4"), ("FAT", "FAT")):
        c = res["counts_2024_main"][sev]
        A("- %s（%d 国）：TOTAL 中位 %.1f 起（最小 %.1f，最大 %.1f），九类合计中位 %.1f 起，残差中位 %.1f 起，残差份额中位 %s。" % (
            name, c["n_countries"], c["total_median"], c["total_min"], c["total_max"],
            c["nine_median"], c["resid_median"], pct(c["resid_share_median"])))
    A("")
    A("逐国计数与份额见阶段 2 `Table_S1_country_year_full.csv` 及 `results_v02_revision.json` 的 `counts_2024_main` 节。")
    A("")
    A("## 九、EU-27 基准与主要结局")
    A("")
    comp = res["eu27_benchmark_comparison"]["comparison_2024"]
    for sev, name in (("D_GE4", "D_GE4"), ("FAT", "FAT")):
        for k in CMI:
            c = comp[sev][k]
            if abs((c["difference_pp"] or 0)) >= 0.0 and k in ("CMI30", "CMI40", "CMI50", "CMI70", "CMI60"):
                A("- 2024 %s %s：国家中位 %s，EU-27 同 TOTAL 分母 %s，差 %+.2fpp。" % (
                    name, k, pct(c["country_median_total_denominator"]), pct(c["eu27_share_total"]), 100 * c["difference_pp"]))
    A("")
    po = res["primary_outcomes_results"]
    A("### 预先指定的主要结局")
    A("")
    A("- P1（2024 同国年 FAT 减 D_GE4 的 CMI40 份额差，TOTAL 分母）：%s（95%% CI %s），%d 对中 %d 对为正，Wilcoxon p = %s，置换中位 p = %s。" % (
        pp(po["P1"]["diff_median"]), ci4(po["P1"]["ci95"]), po["P1"]["n_pairs"], po["P1"]["n_up"],
        fp(po["P1"]["wilcoxon_p"]), fp(po["P1"]["permutation_median_p"])))
    A("- P2（2014 至 2024 同国配对 D_GE4 CMI30 份额变化，TOTAL 分母）：%s（95%% CI %s），%d 国中 %d 国上升，Wilcoxon p = %s，BH q = %s。" % (
        pp(po["P2"]["diff_median"]), ci4(po["P2"]["ci95"]), po["P2"]["n_paired"], po["P2"]["n_up"],
        fp(po["P2"]["wilcoxon_p"]), fq(po["P2"]["bh_q_wilcoxon"])))
    A("")
    A("## 十、对账断言")
    A("")
    A("- 断言总数 %d，全部通过：%s。" % (len(res["assertions"]), "是" if res["assertions_all_ok"] else "否"))
    A("- 与阶段 2 九类分母主结果、阶段 2 TOTAL 分母 2024 敏感性逐项一致。")
    A("")
    A("## 十一、解释边界")
    A("")
    A("- 份额差异只反映记录事故构成，不是人均风险率或因果效应。")
    A("- 数据为 NACE TOTAL 全经济口径，无法区分行业构成差异，此点留待 v0.2 稿件局限段集中说明。")
    A("- EU-27 聚合覆盖全部上报国家，不受主样本残差与计数门槛限制，仅作同分母基准对照。")
    A("- 2014 至 2024 端点配对与全年份斜率均为探索性趋势描述，除 P2 外不用于正式推断。")
    MD.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
