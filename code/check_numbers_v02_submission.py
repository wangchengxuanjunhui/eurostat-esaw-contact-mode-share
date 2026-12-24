# -*- coding: utf-8 -*-
"""Validate key numbers and citation order in Manuscript_draft_v0.2_submission.md against
results_stage2.json, results_v02_revision.json and v02_tables_supplement.json."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
STAGE2 = BASE.parent / "阶段2-Eurostat接触方式"
RES = json.loads((STAGE2 / "results_stage2.json").read_text(encoding="utf-8"))
REV = json.loads((STAGE2 / "results_v02_revision.json").read_text(encoding="utf-8"))
SUP = json.loads((Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round008_eurostat_contact") / "v02_tables_supplement.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.2_submission.md").read_text(encoding="utf-8")
CATS = ["CMI10", "CMI20", "CMI30", "CMI40", "CMI50", "CMI60", "CMI70", "CMI80", "CMI90"]
fails = []


def close(a, b, tol=0.00015):
    return abs(float(a) - float(b)) <= tol


def expect(phrase):
    if phrase not in TXT:
        fails.append(f"missing phrase: {phrase}")


def norm(s):
    return (s.replace("\u2212", "-").replace("\u2013", "-").replace("−", "-")
             .replace("<", "").strip())


def nums(cell):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", norm(cell))]


def rng(cell):
    s = cell.replace("\u2212", "-").replace("−", "-").replace("\u2013", "|").replace(" to ", "|")
    return [float(norm(part)) for part in s.split("|")]


def fmt2(x, scale=100):
    return f"{x * scale + 1e-9:.2f}"


def fmtp(p):
    if p < 0.0001:
        return "<0.0001"
    return f"{p + 1e-9:.4f}" if p < 0.1 else f"{p + 1e-9:.2f}"


# --- Abstract ---
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
n_words = len(m.group(1).split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append(f"abstract too long: {n_words}")
for phrase in [
    "30.73%", "16.48%", "28.00%", "25.00%", "18.56%", "13.24 percentage points",
    "16 of 16 pairs", "2.80 points", "19 of 25", "264 non-fatal (D_GE4) and 194 fatal (FAT)",
]:
    if phrase not in m.group(1):
        fails.append(f"abstract missing: {phrase}")

# --- Stage 2 and v0.2 assertions ---
if RES.get("assertions_all_ok") is not True or len(RES.get("assertions", [])) != 32:
    fails.append("stage2 assertions not 32/32")
if REV.get("assertions_all_ok") is not True or len(REV.get("assertions", [])) != 41:
    fails.append("revision assertions not 41/41")

# --- Sample flow unchanged ---
sf = RES["sample_flow"]
for key, stated in [("grid_country_years", 341), ("ge4_total_pos", 335), ("ge4_valid", 318),
                    ("ge4_main", 264), ("ge4_main_countries", 29), ("ge4_main_2024", 26),
                    ("fat_total_pos", 335), ("fat_valid", 316), ("fat_main", 194),
                    ("fat_main_countries", 26), ("fat_main_2024", 19), ("flag_b_country_years", 36)]:
    if sf[key] != stated:
        fails.append(f"sample_flow.{key}: {sf[key]} != {stated}")

# --- Table 1 absolute counts ---
for phrase in ["17,948.5 (1,320–761,309)", "54.0 (0.76%)", "55.0 (25–830)", "1.0 (0.75%)", "Table S1 (341 country-years)"]:
    expect(phrase)

# --- Table 2 Panel A: all valid (supplement) + main (revision) ---
for sev, grp, rec in [("D_GE4", "all", SUP["y2024_all_valid_total"]["D_GE4"]),
                      ("D_GE4", "main", REV["y2024_total"]["D_GE4"]),
                      ("FAT", "all", SUP["y2024_all_valid_total"]["FAT"]),
                      ("FAT", "main", REV["y2024_total"]["FAT"])]:
    for c in CATS:
        r = rec[c]
        s = f"{fmt2(r['median'])}% ({fmt2(r['q1'])}–{fmt2(r['q3'])})"
        if s not in TXT:
            fails.append(f"Table2 {sev} {grp} {c}: missing '{s}'")
# Panel B CIs (main)
for sev in ["D_GE4", "FAT"]:
    for c in CATS:
        ci = REV["y2024_total"][sev][c]["ci95"]
        s = f"{fmt2(ci[0])}–{fmt2(ci[1])}"
        if s not in TXT:
            fails.append(f"Table2 CI {sev} {c}: missing '{s}'")
# Panel C extremes
for phrase in ["HU 20.04%, NL 20.27%, BE 22.27%", "BG 40.08%, EL 50.45%, CH 51.61%",
               "LT 6.43%, NL 7.47%, SE 9.93%", "MT 21.21%, LV 21.30%, CY 22.73%",
               "NL 7.69%, FR 12.29%, NO 16.00%", "PL 34.80%, LV 40.00%, BG 41.25%",
               "CH 1.85%, FR 3.73%, RO 4.91%", "ES 32.59%, AT 38.84%, FI 41.67%"]:
    expect(phrase)

# --- Table 3 annual medians (parse table rows) ---
t3_block = TXT.split("### Table 3.")[1].split("### Table 4.")[0]
seen_years = set()
for line in t3_block.splitlines():
    if not re.match(r"\|\s*20\d\d\s*\|", line):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    y = cells[0]
    seen_years.add(y)
    g = REV["annual_medians_total"]["D_GE4"][y]
    f = REV["annual_medians_total"]["FAT"][y]
    exp = [str(g["n"]), fmt2(g["CMI30"]), fmt2(g["CMI40"]), fmt2(g["CMI50"]), fmt2(g["CMI70"]),
           str(f["n"]), fmt2(f["CMI40"]), fmt2(f["CMI30"]), fmt2(f["CMI60"])]
    got = [c.replace("%", "") for c in cells[1:]]
    if got != exp:
        fails.append(f"Table3 {y}: {got} != {exp}")
if seen_years != {"2014", "2015", "2016", "2017", "2018", "2019", "2021", "2022", "2023", "2024"}:
    fails.append(f"Table3 years mismatch: {sorted(seen_years)}")

# --- Table 4 paired changes ---
t4_block = TXT.split("### Table 4.")[1].split("### Table 5.")[0]
def parse_pp_row(line):
    cells = [c.strip() for c in line.strip("|").split("|")]
    cat = cells[0].split()[0]
    med = float(norm(cells[1]))
    q = rng(cells[2])
    ci = rng(cells[3])
    ud = [int(x) for x in re.findall(r"\d+", cells[4])]
    p = float(norm(cells[5])); qv = float(norm(cells[6]))
    return cat, med, q, ci, ud, p, qv

def check_pp(panel_key, sev):
    sec = t4_block.split(panel_key)[1].split("**Panel B.")[0]
    rows = {}
    for line in sec.splitlines():
        if re.match(r"\|\s*CMI\d\d", line):
            rows[line.split("|")[1].strip().split()[0]] = parse_pp_row(line)
    rec = REV["paired_2014_2024_total"][sev]
    if len(rows) != 9:
        fails.append(f"Table4 {sev}: {len(rows)} rows != 9")
    for c in CATS:
        x = rec[c]
        if c not in rows:
            fails.append(f"Table4 {sev} missing {c}"); continue
        cat, med, q, ci, ud, p, qv = rows[c]
        checks = [
            ("median", med, round(x["diff_median"] * 100, 2)),
            ("q1", q[0], round(x["q1"] * 100, 2)), ("q3", q[1], round(x["q3"] * 100, 2)),
            ("ci_lo", ci[0], round(x["ci95"][0] * 100, 2)), ("ci_hi", ci[1], round(x["ci95"][1] * 100, 2)),
        ]
        for name, got, exp in checks:
            if abs(got - exp) > 0.011:
                fails.append(f"Table4 {sev} {c} {name}: {got} != {exp}")
        if abs(ud[0] - x["n_up"]) + abs(ud[1] - x["n_down"]) != 0:
            fails.append(f"Table4 {sev} {c} up/down {ud} != {x['n_up']}/{x['n_down']}")
        if abs(p - float(fmtp(x["tests"]["wilcoxon"]["p_two_sided"]).replace("<", ""))) > 1e-6:
            fails.append(f"Table4 {sev} {c} p {p} != {x['tests']['wilcoxon']['p_two_sided']}")
        if abs(qv - float(fmtp(x["bh_q_wilcoxon"]).replace("<", ""))) > 1e-6:
            fails.append(f"Table4 {sev} {c} q {qv} != {x['bh_q_wilcoxon']}")

check_pp("**Panel A.", "D_GE4")
check_pp("**Panel B.", "FAT")

# --- Table 5 FAT minus D_GE4 ---
t5_block = TXT.split("### Table 5.")[1].split("### Table 6.")[0]
def parse_fm_row(line):
    cells = [c.strip() for c in line.strip("|").split("|")]
    cat = cells[0].split()[0]
    med = float(norm(cells[1]))
    q = rng(cells[2])
    ci = rng(cells[3])
    pairs = [int(x) for x in re.findall(r"\d+", cells[4])]
    p = float(norm(cells[5])); qv = float(norm(cells[6]))
    return cat, med, q, ci, pairs, p, qv

def check_fm(panel_key, key):
    sec = t5_block.split(panel_key)[1].split("**Panel B.")[0]
    rows = {}
    for line in sec.splitlines():
        if re.match(r"\|\s*CMI\d\d", line):
            rows[line.split("|")[1].strip().split()[0]] = parse_fm_row(line)
    rec = REV["fat_minus_ge4_total"][key]
    if len(rows) != 9:
        fails.append(f"Table5 {key}: {len(rows)} rows != 9")
    for c in CATS:
        x = rec[c]
        if c not in rows:
            fails.append(f"Table5 {key} missing {c}"); continue
        cat, med, q, ci, pairs, p, qv = rows[c]
        if abs(med - round(x["diff_median"] * 100, 2)) > 0.011:
            fails.append(f"Table5 {key} {c} median {med} != {x['diff_median']*100:.2f}")
        for got, exp, nm in [(q[0], round(x["q1"] * 100, 2), "q1"), (q[1], round(x["q3"] * 100, 2), "q3"),
                             (ci[0], round(x["ci95"][0] * 100, 2), "ci_lo"), (ci[1], round(x["ci95"][1] * 100, 2), "ci_hi")]:
            if abs(got - exp) > 0.011:
                fails.append(f"Table5 {key} {c} {nm}: {got} != {exp}")
        if pairs != [x["n_up"], x["n_up"] + x["n_down"]]:
            fails.append(f"Table5 {key} {c} pairs {pairs} != {x['n_up']}/{x['n_up']+x['n_down']}")
        pt = x["tests_country_mean"]["wilcoxon"]["p_two_sided"] if key == "pooled" else x["tests"]["wilcoxon"]["p_two_sided"]
        if abs(p - float(fmtp(pt).replace("<", ""))) > 1e-6:
            fails.append(f"Table5 {key} {c} p {p} != {pt}")
        if abs(qv - float(fmtp(x["bh_q_wilcoxon"]).replace("<", ""))) > 1e-6:
            fails.append(f"Table5 {key} {c} q {qv} != {x['bh_q_wilcoxon']}")

check_fm("**Panel A.", "pooled")
check_fm("**Panel B.", "y2024")

# --- Primary outcomes ---
p1 = REV["primary_outcomes_results"]["P1"]
p2 = REV["primary_outcomes_results"]["P2"]
for phrase in [f"+{p1['diff_median']*100:.2f}", f"{p1['n_up']} of {p1['n_pairs']}",
               f"+{p2['diff_median']*100:.2f}", f"{p2['n_up']} of {p2['n_paired']}",
               f"p = {fmtp(p1['wilcoxon_p'])}", f"p = {fmtp(p2['wilcoxon_p'])}"]:
    expect(phrase)

# --- Table 6 sensitivity (TOTAL) ---
st = SUP["sensitivity_total"]
for th in ["0", "10", "20", "30", "50", "100"]:
    r = st["fat_min_count"][th]
    line_parts = [str(r["pooled_n"]), fmt2(r["pooled_CMI40"]) + "%", fmt2(r["pooled_CMI30"]) + "%",
                  str(r["y2024_n"]), fmt2(r["y2024_CMI40"]) + "%", fmt2(r["y2024_CMI30"]) + "%"]
    if not re.search(r"\|\s*" + th + r"\s*\|.*" + re.escape(" | ".join(line_parts)), TXT):
        fails.append(f"Table6B threshold {th}: {line_parts}")
for key, exp in [("0.1", ("246", "28.95%", "24", "31.24%", "175", "30.28%", "16", "26.56%")),
                 ("0.2", ("264", "28.67%", "26", "30.73%", "194", "28.71%", "19", "25.00%")),
                 ("0.3", ("277", "28.43%", "27", "30.50%", "208", "28.13%", "20", "25.00%")),
                 ("0.5", ("281", "28.31%", "28", "30.23%", "223", "27.27%", "21", "25.00%")),
                 ("1.0", ("283", "28.19%", "29", "29.97%", "232", "26.85%", "22", "25.00%"))]:
    r = st["resid_threshold"][key]
    got = (str(r["ge4_pooled_n"]), fmt2(r["ge4_pooled_CMI30"]) + "%", str(r["ge4_2024_n"]), fmt2(r["ge4_2024_CMI30"]) + "%",
           str(r["fat_pooled_n"]), fmt2(r["fat_pooled_CMI40"]) + "%", str(r["fat_2024_n"]), fmt2(r["fat_2024_CMI40"]) + "%")
    if got != exp:
        fails.append(f"Table6C threshold {key}: {got} != {exp}")
for phrase in ["28.57%", "28.67%", "28.22%", "28.71%",
               "27.88% / 14.72% / 14.64% / 13.85%", "26.10% / 25.39% / 16.71%",
               "26.55% vs 24.00%", "27.91% vs 23.72%", "26.86% vs 23.67%",
               "27.13% vs 23.90%", "27.04% vs 22.69%", "16.53% vs 13.87%", "16.10% (542 / 3,367)"]:
    expect(phrase)

# --- Citation order and references ---
cites = []
refs_start = TXT.index("## References")
for mm in re.finditer(r"\[(\d+(?:[,–-]\s*\d+)*)\]", TXT[:refs_start]):
    for part in re.split(r"[, ]+", mm.group(1)):
        part = part.strip()
        if not part:
            continue
        if "–" in part or "-" in part:
            a, b = re.split(r"[–-]", part)
            cites.extend(range(int(a), int(b) + 1))
        else:
            cites.append(int(part))
seen = []
for cnum in cites:
    if cnum not in seen:
        seen.append(cnum)
print("first-appearance order:", seen)
N_REFS = 18
if seen != list(range(1, N_REFS + 1)):
    fails.append(f"citation order not 1..{N_REFS}: {seen}")
refs_block = TXT[refs_start:]
if len(re.findall(r"^\d+\. ", refs_block, re.M)) != N_REFS:
    fails.append("reference count mismatch")
ih = re.findall(r"Ind Health", refs_block)
print("Industrial Health self-citations:", len(ih))
if not (2 <= len(ih) <= 3):
    fails.append(f"Industrial Health self-citation count {len(ih)} not in 2..3")


# --- Submission-version specific assertions ---
SUBMISSION_EXTRA = [
    "Submission version (v0.2)",
    "Chengxuan WANG1)",
    "School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China",
    "16263597@cumt.edu.cn",
    "ORCID: 0009-0002-9609-2968",
    "Ethics approval and consent to participate:** Not applicable",
    "Consent for publication:** Not applicable (no individual-level data)",
    "Availability of data and materials:** Eurostat ESAW table hsw_ph3_08 (DOI 10.2908/HSW_PH3_08",
    "https://github.com/wangchengxuanjunhui/eurostat-esaw-contact-mode-share",
    "Competing interests:** The author declares no competing interests",
    "Funding:** This research received no specific grant",
    "Authors' contributions:** C.W. designed the study",
    "Acknowledgements:** None",
    "Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant",
    "Reporting guideline:** The study is reported in line with the STROBE statement [18]",
]
for phrase in SUBMISSION_EXTRA:
    expect(phrase)
for ph in ["[To be confirmed]", "[To be completed", "remove before submission", "DRAFT v0.2",
           "internal review draft", "will be deposited", "to be finalised"]:
    if ph in TXT:
        fails.append(f"placeholder left: {ph}")

print("FAILS:", len(fails))
for f in fails[:60]:
    print(" -", f)
raise SystemExit(1 if fails else 0)



