# 数字溯源 · 阶段3-Eurostat接触方式 Manuscript_draft_v0.1

> 来源文件：`../阶段2-Eurostat接触方式/results_stage2.json`（32 项断言全过）、`../阶段2-Eurostat接触方式/contact_panel.csv`（341 国年）、`../阶段2-Eurostat接触方式/Table_S1_country_year_full.csv`
> 断言脚本：`check_numbers_v01.py`（FAILS 0，摘要 198 词，引文首现 1–18，本刊自引 3 条）

## 1. 样本流（§3.1、Table 1）

| 稿件数字 | 来源键 |
|---|---|
| 341 国年（31 国 × 11 年） | `sample_flow.grid_country_years`、`countries` |
| D_GE4 有 TOTAL 335、可算 318、主样本 264（29 国）、2024 主样本 26 国 | `sample_flow.ge4_total_pos / ge4_valid / ge4_main / ge4_main_countries / ge4_main_2024` |
| FAT 有 TOTAL 335、可算 316、主样本 194（26 国）、2024 主样本 19 国 | `sample_flow.fat_total_pos / fat_valid / fat_main / fat_main_countries / fat_main_2024` |
| b 旗标 36 国年（2020 年 29 国、2017 年 3 国、2023 年 2 国、2019 与 2022 各 1 国） | `sample_flow.flag_b_country_years`、`flag_b_by_year` |
| 2014 年 CZ 与 IS 两种严重度九类全零，2024 年 CZ 两种严重度全零、IE 的 FAT 九类全零（TOTAL 29 起） | `数据字典.md` §4、`contact_panel.csv` valid 旗标 |
| 2024 排除国：D_GE4 CZ 零值、FR 30.67%、NO 83.53%、PT 27.32%（UK 无 TOTAL），FAT CZ 与 IE 零值、HR 60.42%、IT 45.23%、SK 28.00%、六国 TOTAL <20（CY 5、EE 14、IS 5、LU 4、MT 4、SI 13） | `excluded_2024`、`excluded_counts_2024`、`contact_panel.csv` 2024 行 |

## 2. 完整度与质量（§3.1、Table 1）

| 稿件数字 | 来源键 |
|---|---|
| D_GE4 覆盖比 0.9900（0.9460–0.9981），≥0.95 占 73.43% | `completeness.D_GE4.nine_over_total_median / q1 / q3 / frac_ge_0.95` |
| FAT 覆盖比 0.9808（0.8718–1.0000），≥0.95 占 62.69% | `completeness.FAT.nine_over_total_median / q1 / q3 / frac_ge_0.95` |
| D_GE4 残差份额中位 1.00%（Q3 5.39%），≤20% 占 87.76% | `completeness.D_GE4.resid_share_median / q3 / frac_resid_le_0.20` |
| FAT 残差份额中位 1.92%（Q3 12.20%），≤20% 占 80.60% | `completeness.FAT.resid_share_median / q3 / frac_resid_le_0.20` |
| 2024 FAT 30 国中位 40 起、最小 4 起，<10 4 国、<20 6 国、<30 11 国、<50 17 国 | `contact_panel.csv` year=2024、total_fat>0，`数据字典.md` §4 |

## 3. 2024 横断面（§3.2、Table 2）

- 主样本九类中位与 Q1–Q3 → `y2024.D_GE4.main.*`、`y2024.FAT.main.*`（脚本逐项断言 9 类 × 4 组）。
- 全有效国中位 → `y2024.D_GE4.all_valid`（n=29）、`y2024.FAT.all_valid`（n=28），FAT 全有效且 ≥20 起 → `y2024.FAT.all_valid_min20`（n=22，CMI40 29.52%、CMI30 28.00%、CMI60 15.15%）。
- bootstrap 95% CI → `bootstrap.D_GE4.y2024`、`bootstrap.FAT.y2024`（Table 2 Panel B）。
- 国别极值（Panel C 与 §3.2 正文）→ `contact_panel.csv` 2024 主样本行（D_GE4 main_ge4=1，FAT main_fat=1）。

## 4. 合并主样本（§3.2 末段、§3.4 口径）

- D_GE4 264 国年 29 国、FAT 194 国年 26 国 → `pooled_main.*.n / n_countries`。
- 合并中位（D_GE4：CMI30 29.36%、CMI50 17.51%、CMI40 15.86%、CMI70 15.64%、CMI60 8.48%、CMI10 2.98%、CMI80 2.88%、CMI90 1.26%、CMI20 0.07%。FAT：CMI40 29.86%、CMI30 23.49%、CMI60 17.26%、CMI10 5.53%、CMI20 4.70%、CMI90 3.74%、CMI50 1.56%、CMI80 1.35%、CMI70 0%）→ `pooled_main.*`，CI → `bootstrap.*.pooled`。

## 5. 年度与配对（§3.3、Table 3–4）

- 2014–2024 年度中位与各年 n（D_GE4 CMI30/CMI40/CMI50/CMI70，FAT CMI40/CMI30/CMI60）→ `annual_medians.D_GE4.*`、`annual_medians.FAT.*`，2020 年 n=1 单列值 → 同表。
- 2014→2024 配对：D_GE4 n=25、FAT n=17，差值中位、Q1–Q3、CI、升降国家数、Wilcoxon p 与置换/符号检验 → `paired_2014_2024.*`（脚本逐类断言 9 类 × 2 组及关键检验 p 值）。
- 注意：`阶段2-Eurostat接触方式/结果.md` §5 表中 FAT−D_GE4 合并样本 4 个类别的 Q1–Q3 与 `results_stage2.json` 不一致（CMI60、CMI70、CMI80、CMI90）。本稿以 `results_stage2.json` 为准，Table 5 Panel A 取值：CMI60 1.86–17.72、CMI70 −20.74 至 −6.41、CMI80 −3.16 至 −0.13、CMI90 −1.55–2.18。

## 6. 同国同年 FAT − D_GE4（§3.4、Table 5）

- 合并 183 对 / 25 国、2024 年 16 对，九类差值中位、Q1–Q3、CI、FAT 更高对数 → `fat_minus_ge4.pooled`、`fat_minus_ge4.y2024`（脚本逐类断言）。
- 国家均值单元检验 p 值 → `fat_minus_ge4.pooled.*.tests_country_mean`、`fat_minus_ge4.y2024.*.tests`。

## 7. 敏感性（§3.5、Table 6）

- FAT 最低计数 0/10/20/30/50/100 → `sensitivity.fat_min_count`（合并与 2024 的 n、CMI40、CMI30、CMI60）。
- 残差份额门槛 10/20/30/50/100% → `sensitivity.resid_threshold`（D_GE4 合并 n 与 CMI30、2024 n 与 CMI30，FAT 合并 n 与 CMI40、2024 n 与 CMI40）。
- b 旗标含剔（D_GE4 CMI30 28.93% n=294 vs 29.36% n=264，FAT CMI40 29.41% n=217 vs 29.86% n=194）→ `sensitivity.flag_b`。
- 2020 单列（D_GE4 28 国 CMI30 28.18%、CMI40 15.42%、CMI50 15.10%、CMI70 14.40%，FAT 20 国 CMI40 26.91%、CMI30 25.39%、CMI60 17.21%）→ `sensitivity.year_2020`。
- TOTAL 分母 2024 → `sensitivity.total_denominator_2024`（D_GE4 CMI30 30.73%、CMI70 16.24%、CMI50 16.48%、CMI40 14.67%。FAT CMI40 25.00%、CMI30 28.00%、CMI60 18.56%、CMI90 3.60%）。
- EU-27 基准 2023 与 2024 → `eu27_benchmark`（2024 FAT 残差 542/3367=16.10%，D_GE4 残差 11.90%。2023 D_GE4 share_total CMI70 24.69% 与 Statistics Explained 的 24.7% 对应）。

## 8. 稿内推导量（非新数据）

- 2014→2024 配对差值与 FAT−D_GE4 配对差以百分点表述（×100），如 D_GE4 CMI30 +2.80 pp = `paired_2014_2024.D_GE4.CMI30.diff_median` 0.0280。
- 12.24% 的国年残差份额 >20% = 1 − `completeness.D_GE4.frac_resid_le_0.20` 0.8776。
- 2024 年 FAT 排除国计数与名称见 `excluded_2024.FAT`（含 UK no_total 条目不纳入 30 个有 TOTAL 国家）。
