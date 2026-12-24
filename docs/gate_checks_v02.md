# 门禁核验 v0.2 — Eurostat ESAW 接触方式构成与严重度梯度（hsw_ph3_08）

- 日期：2026-12-24
- 对象：`Manuscript_draft_v0.2.md`（Industrial Health 格式修订稿，回应 Gate B）

| 检查 | 命令 | 结果 |
|---|---|---|
| 数字与引文断言 | `python check_numbers_v02.py` | FAILS 0。摘要 199 词（≤200），引文首现顺序 1–18 连续，18 条文献齐全，Industrial Health 自引 3 条（#11 Win 2021、#12 Vyas 2011、#13 Ichihara 2019，满足 2–3）。阶段 2 断言 32/32 与 v0.2 修订断言 41/41 全过。样本流 341/335/318/264/194 与 2024 年 26/19 国全对。Table 1 绝对计数、Table 2 全有效与主样本 TOTAL 中位及国家整群 CI、Table 3 全部 10 个年度行、Table 4 配对变化 25/17 对（中位、四分位、CI、升降国数、p、BH q）、Table 5 合并 183 对与 2024 年 16 对（中位、四分位、CI、对数、p、q）、Table 6 最低计数、残差门槛、b 旗标、2020 单列、EU-27 基准与两种分母对照均逐项通过 |
| 中文写作规范 | `python _ops/scripts/writing_check.py Manuscript_draft_v0.2.md` | 通过（Revision_notes_v0.2.md 同过），引号 0、破折号 0、分号 0、省略号 0、AI 腔词无 |
| 投稿机械门禁 | `python ~/.dsh/skills/submission-gate/scripts/gate_text.py Manuscript_draft_v0.2.md` | FAIL 0 / WARN 0，可交付。口径清单逐条人工核对通过：2024 主样本 n=26/19 与全有效 n=29/28、Table 2 四列、合并配对 183 对 25 国、2024 配对 16 对、b 旗标含剔 n=264/294 与 194/217、FAT 门槛 0–100 各 n、EU-27 基准与残差 |
| 写作门禁 | `python ~/.dsh/tools/writing-gate/writing-gate.py Manuscript_draft_v0.2.md` | PASS，AI 率 57.9 low（v0.1 为 56.4 low），警惕性命中 0，防御性命中 1 为合法局限边界表述，人工复核保留 |
| 参考文献 | 沿用 v0.1 的 `References_verified.md` | 17 条带 DOI 记录此前经 reference_verify 全 VERIFIED，另有 1 条 Eurostat Statistics Explained 官方页面，正文引用顺序 1–18 与文献未改 |
| 阶段 2 对账 | `results_stage2.json` + `results_v02_revision.json` + `_src/round008_eurostat_contact/v02_tables_supplement.json` | 阶段 2 断言 32/32 与 v0.2 修订断言 41/41 全过，补充量由 `compute_v02_tables.py` 从 `contact_panel.csv` 离线复算（2024 全有效中位、国别极值、TOTAL 分母阈值敏感性、绝对计数），与 `results_v02_revision.json` 的 2024 主样本中位与绝对计数逐项一致 |
| 图件 | `figures/` | Figure 1–4 沿用已目检的 600 dpi PNG 与 RGB LZW TIFF，图注与 v0.1 逐字一致并标注 nine-category denominator, sensitivity，v0.2 在 Figure legends 以相对路径嵌入 4 张 PNG |

## 本轮未做 / 下一步

- Figure 1–4 按 TOTAL 主分母重绘（当前为九类分母敏感性图件，已在图注标注）
- STROBE 清单 v0.2（对照 v0.2 行号）
- 公开仓库创建与同步（含 Table S1、v0.2 与 v0.2_submission）
- v0.2_submission（作者块与全部声明、数据可得性写入仓库链接）、Industrial Health 排版 review copy、Cover Letter、门 A 逐页目检与投稿

