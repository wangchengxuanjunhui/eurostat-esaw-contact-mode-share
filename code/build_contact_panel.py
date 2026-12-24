# -*- coding: utf-8 -*-
"""round-008 候选 2 · ESAW 伤害接触方式构成与严重度梯度（hsw_ph3_08）阶段 2。

离线只读阶段 1 缓存 ../阶段1-Eurostat接触方式/_cache/hsw_ph3_08_NR_all.json，
产出：
  contact_panel.csv             341 国年 × 两个 severity 的计数/份额/残差/旗标/主样本标记
  Table_S1_country_year_full.csv 341 国年 × 完整逐国年表（含排除原因）
  results_stage2.json           主分析、国家整群 bootstrap、配对检验、门槛与旗标敏感性、对账断言

口径：
  九类接触方式 CMI10..CMI90 为主分母，TOTAL 为官方合计，残差 = TOTAL - 九类合计，
  残差份额 = 1 - 九类合计/TOTAL。
  valid: TOTAL > 0 且九类合计 > 0
  main_ge4: valid + 残差份额 <= 0.20 + 非 b 旗标年
  main_fat: valid + 残差份额 <= 0.20 + 非 b 旗标年 + TOTAL >= 20
  主配对 2014 -> 2024；同国同年 FAT - D_GE4 配对差。
"""
import csv, json, collections, statistics as st, random
from math import erf, sqrt, comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / "阶段1-Eurostat接触方式" / "_cache" / "hsw_ph3_08_NR_all.json"
PANEL = HERE / "contact_panel.csv"
TS1 = HERE / "Table_S1_country_year_full.csv"
OUT = HERE / "results_stage2.json"

CMI = ["CMI10", "CMI20", "CMI30", "CMI40", "CMI50", "CMI60", "CMI70", "CMI80", "CMI90"]
SEV = ["D_GE4", "FAT"]
SEED = 20261223
B = 2000
B_PERM = 20000
RESID_MAX = 0.20
FAT_MIN = 20


def unpack_index(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}; s = 1
    for dim in reversed(ids):
        strides[dim] = s; s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]; idx = cat.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    return ids, sizes, strides, rev


def med(v):
    return round(st.median(v), 4) if v else None


def q1q3(v):
    if not v:
        return None, None
    sv = sorted(v); n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def pctl(v, p):
    sv = sorted(v)
    if not sv:
        return None
    k = int(p * (len(sv) - 1))
    return round(sv[k], 4)


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def cluster_boot_median(groups, seed=SEED, B=B):
    """groups: country -> list[value]；整国重抽样，返回 [lo, hi, boot_median]。"""
    countries = sorted(groups)
    rng = random.Random(seed)
    out = []
    n = len(countries)
    if n == 0:
        return None
    for _ in range(B):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        vals = []
        for g in pick:
            vals.extend(groups[g])
        out.append(st.median(vals))
    return [pctl(out, 0.025), pctl(out, 0.975), round(st.median(out), 4)]


def wilcoxon_signed_rank(diffs):
    """Wilcoxon 符号秩检验（去掉零差，平均秩处理并列，正态近似带并列校正）。"""
    d = [x for x in diffs if x != 0]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z = 0.0; p = 1.0
    else:
        z = (W - mu) / sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def sign_flip_permutation(diffs, seed=SEED, Bp=B_PERM):
    """配对符号翻转置换检验：统计量取均值差，双侧 p。"""
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    ge = 0
    n = len(diffs)
    for _ in range(Bp):
        s = 0.0
        for x in diffs:
            if rng.random() < 0.5:
                s -= x
            else:
                s += x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (Bp + 1), 4)}


def sign_flip_permutation_median(diffs, seed=SEED, Bp=B_PERM):
    """配对符号翻转置换检验：统计量取中位差（与 Wilcoxon 符号秩同向），双侧 p。"""
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    ge = 0
    n = len(diffs)
    for _ in range(Bp):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (Bp + 1), 4)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 0)
    neg = sum(1 for x in diffs if x < 0)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 4)}


def test_bundle(diffs, seed=SEED):
    return {
        "n": len(diffs),
        "median": med(diffs),
        "mean": round(sum(diffs) / len(diffs), 4) if diffs else None,
        "wilcoxon": wilcoxon_signed_rank(diffs),
        "permutation": sign_flip_permutation(diffs, seed=seed),
        "permutation_median": sign_flip_permutation_median(diffs, seed=seed),
        "sign_test": sign_test(diffs),
    }


def main():
    d = json.loads(CACHE.read_bytes().decode("utf-8"))
    ids, sizes, strides, rev = unpack_index(d)
    data = collections.defaultdict(dict)        # (geo, time, severity) -> modinj -> value （仅国家）
    all_values = collections.defaultdict(dict)  # 含聚合代码，供 EU27 基准用
    flag_geo_year = set()
    for k, v in d["value"].items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        g = rec["geo"]
        all_values[(g, rec["time"], rec["severity"])][rec["modinj"]] = float(v)
        if is_country(g):
            data[(g, rec["time"], rec["severity"])][rec["modinj"]] = float(v)
    for k, fl in (d.get("status") or {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        if is_country(rec["geo"]) and "b" in str(fl):
            flag_geo_year.add((rec["geo"], rec["time"]))
    geos = sorted({g for (g, t, s) in data})
    years = sorted({t for (g, t, s) in data})
    flag_by_year = collections.Counter(t for g, t in flag_geo_year)

    # ---------- 面板 ----------
    rows = []
    for g in geos:
        for y in years:
            row = {"geo": g, "year": y, "flag_b": int((g, y) in flag_geo_year)}
            for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
                dd = data.get((g, y, sev), {})
                total = dd.get("TOTAL")
                vals = {k: dd.get(k) for k in CMI}
                nine = sum(vals[k] or 0.0 for k in CMI)
                has_total = total is not None and total > 0
                row["total_" + suf] = total
                row["nine_" + suf] = nine if has_total else None
                row["resid_" + suf] = round(total - nine, 6) if has_total else None
                row["cov_" + suf] = round(nine / total, 6) if has_total else None
                row["resid_share_" + suf] = round(1.0 - nine / total, 6) if has_total else None
                for k in CMI:
                    row["n_%s_%s" % (k.lower(), suf)] = vals[k]
                    row["share_%s_%s" % (k.lower(), suf)] = (
                        round((vals[k] or 0.0) / nine, 6) if has_total and nine > 0 else None)
                    row["tshare_%s_%s" % (k.lower(), suf)] = (
                        round((vals[k] or 0.0) / total, 6) if has_total and total > 0 else None)
                valid = int(bool(has_total) and nine > 0)
                row["valid_" + suf] = valid
                if sev == "D_GE4":
                    row["main_ge4"] = int(valid and row["resid_share_" + suf] <= RESID_MAX and row["flag_b"] == 0)
                    row["main_ge4_b_incl"] = int(valid and row["resid_share_" + suf] <= RESID_MAX)
                    if row["main_ge4"] == 1:
                        row["excl_ge4"] = "main"
                    elif not has_total:
                        row["excl_ge4"] = "no_total"
                    elif nine <= 0:
                        row["excl_ge4"] = "zero_nine"
                    elif row["resid_share_" + suf] > RESID_MAX and row["flag_b"]:
                        row["excl_ge4"] = "resid_gt20+flag_b"
                    elif row["resid_share_" + suf] > RESID_MAX:
                        row["excl_ge4"] = "resid_gt20"
                    else:
                        row["excl_ge4"] = "flag_b"
                else:
                    row["fat_min20"] = int(valid and total >= FAT_MIN)
                    row["main_fat"] = int(valid and row["resid_share_" + suf] <= RESID_MAX
                                          and row["flag_b"] == 0 and total >= FAT_MIN)
                    row["main_fat_b_incl"] = int(valid and row["resid_share_" + suf] <= RESID_MAX
                                                 and total >= FAT_MIN)
                    if row["main_fat"] == 1:
                        row["excl_fat"] = "main"
                    elif not has_total:
                        row["excl_fat"] = "no_total"
                    elif nine <= 0:
                        row["excl_fat"] = "zero_nine"
                    else:
                        reasons = []
                        if row["resid_share_" + suf] > RESID_MAX:
                            reasons.append("resid_gt20")
                        if row["flag_b"]:
                            reasons.append("flag_b")
                        if total < FAT_MIN:
                            reasons.append("total_lt20")
                        row["excl_fat"] = "+".join(reasons) if reasons else "main"
            rows.append(row)
    fields = list(rows[0].keys())
    with open(PANEL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(rows)

    # ---------- Table S1 ----------
    ts1_fields = ["geo", "year", "flag_b"]
    for suf in ("ge4", "fat"):
        ts1_fields += ["total_" + suf, "nine_" + suf, "resid_" + suf, "resid_share_" + suf, "cov_" + suf]
        ts1_fields += ["n_%s_%s" % (k.lower(), suf) for k in CMI]
        ts1_fields += ["share_%s_%s" % (k.lower(), suf) for k in CMI]
        ts1_fields += ["tshare_%s_%s" % (k.lower(), suf) for k in CMI]
        ts1_fields += ["valid_" + suf, "main_" + suf, "excl_" + suf]
    with open(TS1, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ts1_fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in ts1_fields})

    # ---------- 辅助 ----------
    def subset(sev, pred):
        suf = "ge4" if sev == "D_GE4" else "fat"
        return [r for r in rows if pred(r, suf)]

    def share_key(sev, k, denom="nine"):
        suf = "ge4" if sev == "D_GE4" else "fat"
        if denom == "total":
            return "tshare_%s_%s" % (k.lower(), suf)
        return "share_%s_%s" % (k.lower(), suf)

    def dist(rs, sev, k, denom="nine"):
        vals = [r[share_key(sev, k, denom)] for r in rs if r[share_key(sev, k, denom)] is not None]
        q1, q3 = q1q3(vals)
        return {"n": len(vals), "median": med(vals), "q1": q1, "q3": q3,
                "min": round(min(vals), 4) if vals else None,
                "max": round(max(vals), 4) if vals else None}

    def summary_all(rs, sev, denom="nine"):
        out = {k: dist(rs, sev, k, denom) for k in CMI}
        out["ranked"] = sorted(CMI, key=lambda k: out[k]["median"] or 0, reverse=True)
        out["n_countries"] = len({r["geo"] for r in rs})
        return out

    def groups_for(rs, sev, k, denom="nine"):
        g = collections.defaultdict(list)
        for r in rs:
            v = r[share_key(sev, k, denom)]
            if v is not None:
                g[r["geo"]].append(v)
        return g

    main4 = subset("D_GE4", lambda r, s: r["main_ge4"] == 1)
    mainf = subset("FAT", lambda r, s: r["main_fat"] == 1)
    valid4 = subset("D_GE4", lambda r, s: r["valid_ge4"] == 1)
    validf = subset("FAT", lambda r, s: r["valid_fat"] == 1)

    res = {"generated": "2026-12-24", "dataset": "hsw_ph3_08 (Eurostat ESAW, NR, contact mode of injury, NACE TOTAL)",
           "seed": SEED, "bootstrap_B": B, "permutation_B": B_PERM,
           "categories": CMI, "resid_max": RESID_MAX, "fat_min": FAT_MIN}

    # 样本流
    res["sample_flow"] = {
        "grid_country_years": len(rows), "countries": len(geos), "years": [years[0], years[-1]],
        "ge4_total_pos": len(subset("D_GE4", lambda r, s: r["total_ge4"] is not None and r["total_ge4"] > 0)),
        "ge4_valid": len(valid4), "ge4_main": len(main4), "ge4_main_countries": len({r["geo"] for r in main4}),
        "ge4_main_2024": len([r for r in main4 if r["year"] == "2024"]),
        "fat_total_pos": len(subset("FAT", lambda r, s: r["total_fat"] is not None and r["total_fat"] > 0)),
        "fat_valid": len(validf), "fat_main": len(mainf), "fat_main_countries": len({r["geo"] for r in mainf}),
        "fat_main_2024": len([r for r in mainf if r["year"] == "2024"]),
        "flag_b_country_years": len(flag_geo_year), "flag_b_by_year": dict(sorted(flag_by_year.items())),
    }
    # 覆盖与残差汇总
    res["completeness"] = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        rs = subset(sev, lambda r, s: r["total_" + s] is not None and r["total_" + s] > 0)
        cov = [r["cov_" + suf] for r in rs]
        resid = [r["resid_share_" + suf] for r in rs]
        res["completeness"][sev] = {
            "n_country_years_with_TOTAL": len(rs),
            "nine_over_total_median": med(cov), "nine_over_total_q1": q1q3(cov)[0], "nine_over_total_q3": q1q3(cov)[1],
            "frac_ge_0.95": round(sum(1 for x in cov if x >= 0.95) / len(cov), 4),
            "resid_share_median": med(resid), "resid_share_q3": q1q3(resid)[1],
            "frac_resid_le_0.20": round(sum(1 for x in resid if x <= 0.20) / len(resid), 4),
            "n_by_year": dict(sorted(collections.Counter(r["year"] for r in rs).items())),
        }

    # 2024 全部有效 vs 主样本
    res["y2024"] = {}
    for sev in SEV:
        all_v = subset(sev, lambda r, s: r["valid_" + s] == 1 and r["year"] == "2024")
        main_v = [r for r in (main4 if sev == "D_GE4" else mainf) if r["year"] == "2024"]
        res["y2024"][sev] = {"all_valid": summary_all(all_v, sev), "main": summary_all(main_v, sev)}
        if sev == "FAT":
            m20 = [r for r in all_v if r["total_fat"] >= 20]
            res["y2024"]["FAT"]["all_valid_min20"] = summary_all(m20, "FAT")

    # 合并主样本
    res["pooled_main"] = {"D_GE4": summary_all(main4, "D_GE4"), "FAT": summary_all(mainf, "FAT")}

    # 年度中位
    res["annual_medians"] = {}
    for sev in SEV:
        rs_all = main4 if sev == "D_GE4" else mainf
        annual = {}
        for y in years:
            rs = [r for r in rs_all if r["year"] == y]
            annual[y] = {"n": len(rs)}
            for k in CMI:
                annual[y][k] = dist(rs, sev, k)["median"]
        res["annual_medians"][sev] = annual

    # 国家整群 bootstrap CI
    KEY4 = ["CMI30", "CMI70", "CMI50", "CMI40", "CMI60"]
    KEYF = ["CMI40", "CMI30", "CMI60", "CMI90", "CMI20"]
    res["bootstrap"] = {}
    for sev, keys in (("D_GE4", KEY4), ("FAT", KEYF)):
        rs_all = main4 if sev == "D_GE4" else mainf
        rs24 = [r for r in rs_all if r["year"] == "2024"]
        res["bootstrap"][sev] = {"y2024": {}, "pooled": {}}
        for k in keys:
            res["bootstrap"][sev]["y2024"][k] = cluster_boot_median(groups_for(rs24, sev, k))
            res["bootstrap"][sev]["pooled"][k] = cluster_boot_median(groups_for(rs_all, sev, k))

    # 2014 -> 2024 同国配对（主样本）
    res["paired_2014_2024"] = {}
    for sev, keys in (("D_GE4", KEY4), ("FAT", KEYF)):
        rs_all = main4 if sev == "D_GE4" else mainf
        by = collections.defaultdict(dict)
        for r in rs_all:
            if r["year"] in ("2014", "2024"):
                by[r["geo"]][r["year"]] = r
        common = sorted(g for g in by if "2014" in by[g] and "2024" in by[g])
        out = {"n_paired": len(common), "countries": common}
        for k in CMI:
            key = share_key(sev, k)
            diffs = [by[g]["2024"][key] - by[g]["2014"][key] for g in common]
            item = {"diff_median": med(diffs), "q1": q1q3(diffs)[0], "q3": q1q3(diffs)[1],
                    "n_up": sum(1 for x in diffs if x > 0), "n_down": sum(1 for x in diffs if x < 0)}
            if k in keys:
                grp = {g: [by[g]["2024"][key] - by[g]["2014"][key]] for g in common}
                item["ci95"] = cluster_boot_median(grp)
                item["tests"] = test_bundle(diffs)
            out[k] = item
        res["paired_2014_2024"][sev] = out

    # 同国同年 FAT - D_GE4 配对差（主样本）
    idxf = {(r["geo"], r["year"]): r for r in mainf}
    joined = [(r4, idxf[(r4["geo"], r4["year"])]) for r4 in main4 if (r4["geo"], r4["year"]) in idxf]
    res["fat_minus_ge4"] = {"pooled": {"n_pairs": len(joined), "n_countries": len({a["geo"] for a, b in joined})}}
    res["fat_minus_ge4"]["y2024"] = {"n_pairs": len([1 for a, b in joined if a["year"] == "2024"])}
    for k in CMI:
        diffs = [b[share_key("FAT", k)] - a[share_key("D_GE4", k)] for a, b in joined]
        item = {"diff_median": med(diffs), "q1": q1q3(diffs)[0], "q3": q1q3(diffs)[1],
                "n_up": sum(1 for x in diffs if x > 0), "n_down": sum(1 for x in diffs if x < 0)}
        if k in ("CMI40", "CMI30", "CMI60", "CMI50"):
            grp = collections.defaultdict(list)
            for (a, b), dv in zip(joined, diffs):
                grp[a["geo"]].append(dv)
            item["ci95"] = cluster_boot_median(grp)
            cdiff = [sum(v) / len(v) for v in grp.values()]
            item["tests_country_mean"] = test_bundle(cdiff)
        diffs24 = [b[share_key("FAT", k)] - a[share_key("D_GE4", k)] for a, b in joined if a["year"] == "2024"]
        if k in ("CMI40", "CMI30", "CMI60", "CMI50"):
            grp24 = collections.defaultdict(list)
            for a, b in joined:
                if a["year"] == "2024":
                    grp24[a["geo"]].append(b[share_key("FAT", k)] - a[share_key("D_GE4", k)])
            item24 = {"diff_median": med(diffs24), "n_up": sum(1 for x in diffs24 if x > 0),
                      "n_down": sum(1 for x in diffs24 if x < 0),
                      "ci95": cluster_boot_median(grp24), "tests": test_bundle(diffs24)}
        else:
            item24 = {"diff_median": med(diffs24), "n_up": sum(1 for x in diffs24 if x > 0),
                      "n_down": sum(1 for x in diffs24 if x < 0)}
        res["fat_minus_ge4"]["y2024"][k] = item24
        res["fat_minus_ge4"]["pooled"][k] = item

    # ---------- 敏感性 ----------
    sens = {}
    fat_pool_base = [r for r in validf if r["resid_share_fat"] <= RESID_MAX and r["flag_b"] == 0]
    sens["fat_min_count"] = {}
    for thr in [0, 10, 20, 30, 50, 100]:
        rs = [r for r in fat_pool_base if r["total_fat"] >= thr]
        rs24 = [r for r in rs if r["year"] == "2024"]
        sens["fat_min_count"][str(thr)] = {
            "pooled_n": len(rs),
            "pooled": {k: med([r[share_key("FAT", k)] for r in rs]) for k in ("CMI40", "CMI30", "CMI60", "CMI90")},
            "y2024_n": len(rs24),
            "y2024": {k: med([r[share_key("FAT", k)] for r in rs24]) for k in ("CMI40", "CMI30", "CMI60", "CMI90")},
        }
    sens["resid_threshold"] = {}
    for thr in [0.10, 0.20, 0.30, 0.50, 1.00]:
        rs4 = [r for r in valid4 if r["resid_share_ge4"] <= thr and r["flag_b"] == 0]
        rsf = [r for r in validf if r["resid_share_fat"] <= thr and r["flag_b"] == 0 and r["total_fat"] >= FAT_MIN]
        rs424 = [r for r in rs4 if r["year"] == "2024"]
        rsf24 = [r for r in rsf if r["year"] == "2024"]
        sens["resid_threshold"][str(thr)] = {
            "ge4_pooled_n": len(rs4), "ge4_pooled_CMI30": med([r[share_key("D_GE4", "CMI30")] for r in rs4]),
            "ge4_2024_n": len(rs424), "ge4_2024_CMI30": med([r[share_key("D_GE4", "CMI30")] for r in rs424]),
            "fat_pooled_n": len(rsf), "fat_pooled_CMI40": med([r[share_key("FAT", "CMI40")] for r in rsf]),
            "fat_2024_n": len(rsf24), "fat_2024_CMI40": med([r[share_key("FAT", "CMI40")] for r in rsf24]),
        }
    sens["flag_b"] = {}
    for sev, key in (("D_GE4", "CMI30"), ("FAT", "CMI40")):
        included = subset(sev, lambda r, s: r["valid_" + s] == 1 and r["resid_share_" + s] <= RESID_MAX
                          and (r["total_fat"] >= FAT_MIN if sev == "FAT" else True))
        excluded = [r for r in included if r["flag_b"] == 0]
        inc24 = [r for r in included if r["year"] == "2024"]
        exc24 = [r for r in excluded if r["year"] == "2024"]
        sens["flag_b"][sev] = {
            "incl_pooled_n": len(included), "incl_pooled": med([r[share_key(sev, key)] for r in included]),
            "excl_pooled_n": len(excluded), "excl_pooled": med([r[share_key(sev, key)] for r in excluded]),
            "incl_2024_n": len(inc24), "incl_2024": med([r[share_key(sev, key)] for r in inc24]),
            "excl_2024_n": len(exc24), "excl_2024": med([r[share_key(sev, key)] for r in exc24]),
        }
    sens["year_2020"] = {}
    for sev in SEV:
        suf = "ge4" if sev == "D_GE4" else "fat"
        rs = [r for r in rows if r["year"] == "2020" and r["valid_" + suf] == 1
              and r["resid_share_" + suf] <= RESID_MAX
              and (r["total_fat"] >= FAT_MIN if sev == "FAT" else True)]
        sens["year_2020"][sev] = {"n_countries": len(rs),
                                  "n_flag_b": sum(r["flag_b"] for r in rs),
                                  "medians": {k: med([r[share_key(sev, k)] for r in rs]) for k in CMI}}
    sens["total_denominator_2024"] = {}
    for sev, rs in (("D_GE4", [r for r in main4 if r["year"] == "2024"]),
                    ("FAT", [r for r in mainf if r["year"] == "2024"])):
        out = {}
        for k in (("CMI30", "CMI70", "CMI50", "CMI40") if sev == "D_GE4" else ("CMI40", "CMI30", "CMI60", "CMI90")):
            vals = [r[share_key(sev, k, "total")] for r in rs if r[share_key(sev, k, "total")] is not None]
            out[k] = {"median": med(vals), "n": len(vals)}
        sens["total_denominator_2024"][sev] = out
    res["sensitivity"] = sens

    # EU27 官方聚合基准
    def eu_val(y, sev):
        dd = all_values.get(("EU27_2020", y, sev), {})
        tot = dd.get("TOTAL", 0) or 0
        nine = sum(dd.get(k, 0) or 0 for k in CMI)
        return {"total": tot, "nine": nine, "resid": round(tot - nine, 3),
                "resid_share": round(1.0 - nine / tot, 4) if tot else None,
                "share9": {k: round((dd.get(k, 0) or 0) / nine, 4) for k in CMI} if nine else {},
                "share_total": {k: round((dd.get(k, 0) or 0) / tot, 4) for k in CMI} if tot else {}}
    res["eu27_benchmark"] = {"2023": {sev: eu_val("2023", sev) for sev in SEV},
                             "2024": {sev: eu_val("2024", sev) for sev in SEV}}

    # 2024 排除清单
    res["excluded_2024"] = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        ex = []
        for r in rows:
            if r["year"] != "2024" or r["main_" + suf] == 1:
                continue
            ex.append({"geo": r["geo"], "total": r["total_" + suf], "nine": r["nine_" + suf],
                       "resid_share": r["resid_share_" + suf], "flag_b": r["flag_b"],
                       "exclusion": r["excl_" + suf]})
        res["excluded_2024"][sev] = ex

    # 2024 有效未入主样本计数（各排除原因组合）
    res["excluded_counts_2024"] = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        c = collections.Counter(r["excl_" + suf] for r in rows
                                if r["year"] == "2024" and r["valid_" + suf] == 1 and r["main_" + suf] == 0)
        res["excluded_counts_2024"][sev] = dict(sorted(c.items()))

    # ---------- 对账断言 ----------
    asserts = []
    def A(name, ok, detail=""):
        asserts.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    sf = res["sample_flow"]
    A("grid_country_years=341", sf["grid_country_years"] == 341, sf["grid_country_years"])
    A("countries=31", sf["countries"] == 31, sf["countries"])
    A("ge4_total_pos=335", sf["ge4_total_pos"] == 335, sf["ge4_total_pos"])
    A("fat_total_pos=335", sf["fat_total_pos"] == 335, sf["fat_total_pos"])
    A("flag_b_country_years=36", sf["flag_b_country_years"] == 36, sf["flag_b_country_years"])
    A("flag_b_2020=29", sf["flag_b_by_year"].get("2020") == 29, sf["flag_b_by_year"].get("2020"))
    c = res["completeness"]
    A("ge4_cov_median_stage1", abs(c["D_GE4"]["nine_over_total_median"] - 0.99) <= 0.0006,
      c["D_GE4"]["nine_over_total_median"])
    A("fat_cov_median_stage1", abs(c["FAT"]["nine_over_total_median"] - 0.9808) <= 0.0006,
      c["FAT"]["nine_over_total_median"])
    A("ge4_frac_ge95_stage1", abs(c["D_GE4"]["frac_ge_0.95"] - 0.7343) <= 0.0006, c["D_GE4"]["frac_ge_0.95"])
    A("fat_frac_ge95_stage1", abs(c["FAT"]["frac_ge_0.95"] - 0.6269) <= 0.0006, c["FAT"]["frac_ge_0.95"])
    A("ge4_n_by_year_2014=31", c["D_GE4"]["n_by_year"].get("2014") == 31, c["D_GE4"]["n_by_year"].get("2014"))
    A("ge4_n_by_year_2019=30", c["D_GE4"]["n_by_year"].get("2019") == 30, c["D_GE4"]["n_by_year"].get("2019"))
    y24 = res["y2024"]
    A("2024_ge4_all_n=29", y24["D_GE4"]["all_valid"]["n_countries"] == 29, y24["D_GE4"]["all_valid"]["n_countries"])
    A("2024_fat_all_n=28", y24["FAT"]["all_valid"]["n_countries"] == 28, y24["FAT"]["all_valid"]["n_countries"])
    A("2024_ge4_all_CMI30=0.2997", abs(y24["D_GE4"]["all_valid"]["CMI30"]["median"] - 0.2997) <= 0.0006,
      y24["D_GE4"]["all_valid"]["CMI30"]["median"])
    A("2024_ge4_all_CMI70=0.1657", abs(y24["D_GE4"]["all_valid"]["CMI70"]["median"] - 0.1657) <= 0.0006,
      y24["D_GE4"]["all_valid"]["CMI70"]["median"])
    A("2024_ge4_all_CMI50=0.1524", abs(y24["D_GE4"]["all_valid"]["CMI50"]["median"] - 0.1524) <= 0.0006,
      y24["D_GE4"]["all_valid"]["CMI50"]["median"])
    A("2024_ge4_all_CMI40=0.1466", abs(y24["D_GE4"]["all_valid"]["CMI40"]["median"] - 0.1466) <= 0.0006,
      y24["D_GE4"]["all_valid"]["CMI40"]["median"])
    A("2024_fat_all_CMI30=0.2808", abs(y24["FAT"]["all_valid"]["CMI30"]["median"] - 0.2808) <= 0.0006,
      y24["FAT"]["all_valid"]["CMI30"]["median"])
    A("2024_fat_all_CMI40=0.2679", abs(y24["FAT"]["all_valid"]["CMI40"]["median"] - 0.2679) <= 0.0006,
      y24["FAT"]["all_valid"]["CMI40"]["median"])
    A("2024_fat_all_CMI60=0.1515", abs(y24["FAT"]["all_valid"]["CMI60"]["median"] - 0.1515) <= 0.0006,
      y24["FAT"]["all_valid"]["CMI60"]["median"])
    A("2024_fat_min20_n=22", y24["FAT"]["all_valid_min20"]["n_countries"] == 22,
      y24["FAT"]["all_valid_min20"]["n_countries"])
    A("2024_fat_min20_CMI40=0.2952", abs(y24["FAT"]["all_valid_min20"]["CMI40"]["median"] - 0.2952) <= 0.0006,
      y24["FAT"]["all_valid_min20"]["CMI40"]["median"])
    A("2024_fat_min20_CMI30=0.28", abs(y24["FAT"]["all_valid_min20"]["CMI30"]["median"] - 0.28) <= 0.0006,
      y24["FAT"]["all_valid_min20"]["CMI30"]["median"])
    # 阶段 1 全有效 2014->2024 配对
    p_all = {}
    for sev in SEV:
        s0 = {r["geo"]: r for r in valid4 if r["year"] == "2014"} if sev == "D_GE4" else {r["geo"]: r for r in validf if r["year"] == "2014"}
        s1 = {r["geo"]: r for r in valid4 if r["year"] == "2024"} if sev == "D_GE4" else {r["geo"]: r for r in validf if r["year"] == "2024"}
        common = sorted(set(s0) & set(s1))
        p_all[sev] = {"n": len(common)}
        for k in ("CMI30", "CMI40", "CMI70", "CMI60"):
            diffs = [s1[g][share_key(sev, k)] - s0[g][share_key(sev, k)] for g in common]
            p_all[sev][k] = med(diffs)
    A("stage1_pair_ge4_n=28", p_all["D_GE4"]["n"] == 28, p_all["D_GE4"]["n"])
    A("stage1_pair_ge4_CMI30=0.0242", abs(p_all["D_GE4"]["CMI30"] - 0.0242) <= 0.0006, p_all["D_GE4"]["CMI30"])
    A("stage1_pair_ge4_CMI40=-0.0182", abs(p_all["D_GE4"]["CMI40"] + 0.0182) <= 0.0006, p_all["D_GE4"]["CMI40"])
    A("stage1_pair_fat_n=27", p_all["FAT"]["n"] == 27, p_all["FAT"]["n"])
    A("stage1_pair_fat_CMI30=0.0253", abs(p_all["FAT"]["CMI30"] - 0.0253) <= 0.0006, p_all["FAT"]["CMI30"])
    A("stage1_pair_fat_CMI40=-0.0129", abs(p_all["FAT"]["CMI40"] + 0.0129) <= 0.0006, p_all["FAT"]["CMI40"])
    # 2024 零值单元
    zero4 = [r["geo"] for r in rows if r["year"] == "2024" and r["total_ge4"] is not None and r["valid_ge4"] == 0]
    A("2024_ge4_zero_only_CZ", zero4 == ["CZ"], zero4)
    zerof = [r["geo"] for r in rows if r["year"] == "2024" and r["total_fat"] is not None and r["valid_fat"] == 0]
    A("2024_fat_zero_CZ_IE", zerof == ["CZ", "IE"], zerof)
    res["assertions"] = asserts
    res["assertions_all_ok"] = all(a["ok"] for a in asserts)

    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written", PANEL, TS1, OUT)
    print("assertions", sum(a["ok"] for a in asserts), "/", len(asserts))
    for a in asserts:
        if not a["ok"]:
            print("FAIL", a)
    print("sample_flow", json.dumps(sf, ensure_ascii=False))
    print("2024 ge4 main", y24["D_GE4"]["main"]["n_countries"],
          [(k, y24["D_GE4"]["main"][k]["median"]) for k in y24["D_GE4"]["main"]["ranked"]])
    print("2024 fat main", y24["FAT"]["main"]["n_countries"],
          [(k, y24["FAT"]["main"][k]["median"]) for k in y24["FAT"]["main"]["ranked"]])
    print("pooled ge4", [(k, res["pooled_main"]["D_GE4"][k]["median"]) for k in res["pooled_main"]["D_GE4"]["ranked"]])
    print("pooled fat", [(k, res["pooled_main"]["FAT"][k]["median"]) for k in res["pooled_main"]["FAT"]["ranked"]])
    print("paired ge4", json.dumps({k: res["paired_2014_2024"]["D_GE4"][k] for k in CMI}, ensure_ascii=False))
    print("paired fat", json.dumps({k: res["paired_2014_2024"]["FAT"][k] for k in CMI}, ensure_ascii=False))
    print("FAT-GE4 pooled", json.dumps(res["fat_minus_ge4"]["pooled"], ensure_ascii=False)[:1500])
    print("FAT-GE4 2024", json.dumps(res["fat_minus_ge4"]["y2024"], ensure_ascii=False)[:1500])
    print("sens", json.dumps(res["sensitivity"], ensure_ascii=False)[:2500])
    print("eu27", json.dumps(res["eu27_benchmark"], ensure_ascii=False)[:1500])
    print("excl2024", json.dumps(res["excluded_2024"], ensure_ascii=False))
    print("exclcounts", json.dumps(res["excluded_counts_2024"], ensure_ascii=False))


if __name__ == "__main__":
    main()
