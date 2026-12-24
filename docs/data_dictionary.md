# 阶段 2 · 数据字典：Eurostat ESAW 伤害接触方式构成与严重度梯度面板（2014–2024）

> 2026-12-24 ｜ round-008 候选 2 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat接触方式/_cache/hsw_ph3_08_NR_all.json`（只读 Eurostat dissemination API 原始响应）
> 脚本：`build_contact_panel.py` → `contact_panel.csv`、`Table_S1_country_year_full.csv`、`results_stage2.json`

## 1. 数据来源与口径

- 主数据集：Eurostat ESAW `hsw_ph3_08`，代码 HSW_PH3_08，标题 "Accidents at work by sex, age, severity, NACE Rev. 2 activity and contact mode of injury"，DOI 10.2908/HSW_PH3_08，API 更新时间 2026-10-21，API 返回 2014–2024 共 11 年。
- 筛选：`unit=NR`（事故计数），`nace_r2=TOTAL`（全部经济活动合计），`sex=T`，`age=TOTAL`，`severity` 取 D_GE4 与 FAT，`modinj` 取 CMI10–CMI90 与 TOTAL 共 10 类，`geo` 保留两字母国家代码（31 国：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK）。
- 维度限制：sex 与 age 均被固定为 T 与 TOTAL（请求口径），无年龄与性别分层。无 UNK 类别，分类不完整以残差体现。
- `D_GE4`：非致死事故（事故后至少 4 个完整日历日缺勤）官方计数。`FAT`：致死事故（事故后 1 年内死亡）官方计数。数据不含 severity 合计 TOTAL 类别。
- 九类接触方式（主分析类别）：CMI10 接触电压温度有害物质、CMI20 溺水掩埋困住、CMI30 与静止物体水平或垂直撞击（受害者在运动）、CMI40 被运动物体撞击或碰撞、CMI50 接触尖锐或粗糙材料介质、CMI60 被夹压（trapped, crushed）、CMI70 身心负荷（physical or mental stress）、CMI80 咬伤或踢伤（动物或人）、CMI90 其他接触方式。
- 主分母为九类合计，另以官方 TOTAL 为分母报告份额，残差 = TOTAL 减九类合计，残差份额 = 1 减 九类合计 / TOTAL。
- 2014–2024 年每年 31 国，2019 起 UK 缺，2024 年 30 国有 TOTAL。2014 年 CZ 与 IS 两种严重度九类计数全为 0，2024 年 CZ 两种严重度全为 0、IE 的 FAT 九类全为 0（TOTAL 29 起），这些国年 valid 记为 0。

## 2. 面板规模

- `contact_panel.csv`：31 国 × 11 年（2014–2024）共 341 个国年网格。
- `D_GE4`：有 TOTAL 大于 0 的 335 个国年，其中九类合计大于 0 可算份额的 318 个。主样本 `main_ge4` 264 个国年、29 国，2024 年 26 国。
- `FAT`：有 TOTAL 大于 0 的 335 个国年，其中九类合计大于 0 可算份额的 316 个。主样本 `main_fat` 194 个国年、26 国，2024 年 19 国。
- `Table_S1_country_year_full.csv`：341 行 × 73 列，含两严重度各 9 类的计数、九类分母份额、TOTAL 分母份额、残差份额、覆盖比、valid 与 main 旗标、排除原因。
- `results_stage2.json` 的 `assertions` 存 32 项与阶段 1 对账断言，全部通过。

## 3. 字段说明（contact_panel.csv）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2014–2024 |
| flag_b | 0/1 | 该国年任一接触方式或严重度单元格带 `b`（时间序列断点）旗标，共 36 个国年（2020 年 29 国，2017 年 3 国，2023 年 2 国，2019 与 2022 各 1 国） |
| total_ge4 | 数值 | D_GE4 的 TOTAL 计数 |
| nine_ge4 | 数值 | D_GE4 的九类接触方式计数合计 |
| resid_ge4 | 数值 | D_GE4 残差 `total_ge4 - nine_ge4` |
| cov_ge4 | 数值 | 覆盖比 `nine_ge4 / total_ge4` |
| resid_share_ge4 | 数值 | 残差份额 `1 - cov_ge4` |
| n_cmi10_ge4 … n_cmi90_ge4 | 数值 | 九类接触方式各自的 D_GE4 计数 |
| share_cmi10_ge4 … share_cmi90_ge4 | 数值 | 九类各自占九类合计的份额（主分母） |
| tshare_cmi10_ge4 … tshare_cmi90_ge4 | 数值 | 九类各自占 TOTAL 的份额（官方分母） |
| valid_ge4 | 0/1 | `total_ge4>0` 且 `nine_ge4>0` |
| main_ge4 | 0/1 | 主样本 D_GE4：`valid_ge4=1`、`resid_share_ge4≤0.20`、`flag_b=0` |
| main_ge4_b_incl | 0/1 | 敏感性用：`valid_ge4=1`、`resid_share_ge4≤0.20`，不剔 b 旗标年 |
| excl_ge4 | 字符 | 排除原因：main、no_total、zero_nine、resid_gt20、flag_b、resid_gt20+flag_b |
| total_fat / nine_fat / resid_fat / cov_fat / resid_share_fat | 数值 | FAT 的对应计数、覆盖比与残差份额 |
| n_cmi10_fat … n_cmi90_fat、share_cmi10_fat … share_cmi90_fat、tshare_cmi10_fat … tshare_cmi90_fat | 数值 | FAT 九类计数、九类分母份额与 TOTAL 分母份额 |
| valid_fat | 0/1 | `total_fat>0` 且 `nine_fat>0` |
| fat_min20 | 0/1 | `valid_fat=1` 且 `total_fat≥20` |
| main_fat | 0/1 | 主样本 FAT：`valid_fat=1`、`resid_share_fat≤0.20`、`flag_b=0`、`total_fat≥20` |
| main_fat_b_incl | 0/1 | 敏感性用：`valid_fat=1`、`resid_share_fat≤0.20`、`total_fat≥20`，不剔 b 旗标年 |
| excl_fat | 字符 | 排除原因：main、no_total、zero_nine、resid_gt20、flag_b、total_lt20 及组合 |

## 4. 缺失与旗标实测

- 覆盖比 `nine/total` 在全部有 TOTAL 的 335 个国年上：D_GE4 中位 0.9900（Q1 0.9460，Q3 0.9981），≥0.95 占 73.43%。FAT 中位 0.9808（Q1 0.8718，Q3 1.0000），≥0.95 占 62.69%。
- 残差份额：D_GE4 中位 1.00%（Q3 5.39%），≤20% 的国年占 87.76%。FAT 中位 1.92%（Q3 12.20%），≤20% 的国年占 80.60%。
- 2024 年 D_GE4 被残差门槛排除：FR 30.67%、NO 83.53%、PT 27.32%。FAT 被残差门槛排除：HR 60.42%、IT 45.23%、SK 28.00%。2024 年零值单元：CZ 两种严重度九类全为 0，IE 的 FAT 九类全为 0（TOTAL 29 起）。FAT 因 TOTAL 小于 20 起排除 6 国：CY 5、EE 14、IS 5、LU 4、MT 4、SI 13 起。UK 2019 起无数据。
- b 旗标：国家层面共 36 个国年带 `b`，其中 2020 年 29 国，2017 年 3 国，2023 年 2 国，2019 与 2022 各 1 国。主样本剔除全部 b 旗标年，2020 年单列报告。
- FAT 最低计数：2024 年 30 国有 TOTAL，中位 40 起、最小 4 起（LU、MT），小于 10 起 4 国、小于 20 起 6 国、小于 30 起 11 国、小于 50 起 17 国，TOTAL ≥20 起 22 国。
