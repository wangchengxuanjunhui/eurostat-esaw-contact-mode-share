# Eurostat ESAW 伤害接触方式构成与严重度梯度：阶段 1 正式查新与可行性简报（round-008 候选 2）

> 日期：2026-12-24 ｜ 性质：阶段 1 正式查新，承接同日《可行性前置核查简报》
> 数据依据：同目录 `stage1_contact_check.json`、`_cache/hsw_ph3_08_NR_all.json`（只读 Eurostat API，未改稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、Europe PMC、PubMed 多源）、web_search，2026-12-24 下午

## 1. 检索式与覆盖

- 检索式 A：`occupational accidents contact mode of injury Eurostat ESAW severity cross-country Europe`，OpenAlex 与 Europe PMC 返回 9 条，Crossref 限流未返回，记为检索缺口。
- 检索式 B：`fatal non-fatal occupational injury mechanism contact mode distribution Europe countries`，OpenAlex、Crossref、Europe PMC 返回 10 条，无同题。
- 检索式 C：`"contact mode of injury" occupational accidents Europe comparison countries`，OpenAlex、Crossref 返回 10 条，无同题。
- 检索式 D：`Eurostat ESAW accidents at work causes circumstances contact mode physical stress European countries`，OpenAlex 与 Europe PMC 返回 9 条，无同题。
- 检索式 E：`mechanism of injury fatal occupational accidents cross-country comparison Europe`，Europe PMC 返回 8 条，OpenAlex 抓取失败，记为检索缺口。
- 检索式 F：`"contact mode" injury occupational accidents national study mechanism`，OpenAlex 与 Europe PMC 返回 10 条，无同题。
- 检索式 G：`occupational accidents impact stationary object struck moving object physical stress comparison severity`，OpenAlex 与 Europe PMC 返回 10 条，无同题。
- 网页核对：检索 Eurostat Statistics Explained 的 Accidents at work 系列，核对官方是否已按接触方式给出跨国比较，并读取《Accidents at work - statistics on causes and circumstances》正文的 Contact mode of injury 一节。

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| [Accidents at work - statistics on causes and circumstances](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances)（Eurostat Statistics Explained，2025 年 11 月取数，2023 年数据） | Contact mode of injury 一节给出 2023 年 EU 层面非致死与致死事故的接触方式构成（非致死身体或精神负荷 24.7%、撞击静止物 24.0%、接触尖锐粗糙物 14.5%、被运动物体撞击 13.0%、无接触或无信息 9.6%，致死被运动物体撞击 23.8%、撞击静止物 21.4%、受困碾压 13.8%、无信息 15.1%），并按 5 个 NACE 部门给出部门份额，Figure 8 仅对建筑部门撞击静止物一项给出 2023 年部分国家数值 | 仅 EU 合计与部门层面，国家级只限建筑部门单一接触方式，未给 31 国全经济口径的接触方式分布、国家间离散、2014–2024 时间变化与同国致死减非致死配对差 |
| [Serious work accidents and their causes - An analysis of data from Eurostat](https://backend.orbit.dtu.dk/ws/files/116635783/Serious_work_accidents_and_their_causes.pdf)（Jørgensen 2015） | 分析 Eurostat 2009–2010 年数据，按危险与事故前事件（身体动作 42%、滑倒绊倒 23%、失控 21.5% 等）比较严重程度 | 口径是事故前事件与原因，不是致伤瞬间的接触方式，亦非 31 国构成比较与同国严重度配对 |
| [Risk Profiling from the European Statistics on Accidents at Work (ESAW) Accidents′ Databases: A Case Study in Construction Sites](https://doi.org/10.3390/ijerph16234748)（Lombardi、Fargnoli、Parise 2019，IJERPH） | 用 ESAW 数据库做建筑工地风险画像 | 单行业案例，不做全部 NACE A,C-N 的跨国接触方式构成与严重度配对 |
| [Analysis of the main components precursors of occupational accidents in the construction industry in Spain (2003–2022)](https://doi.org/10.1016/j.ssci.2025.106902)（de las Heras-Rosas 等 2025，Safety Science） | 西班牙建筑业事故前兆主成分分析 | 单国单行业，无跨国构成 |
| [An analysis of occupational accidents involving national and international construction workers in Spain using the association rule technique](https://doi.org/10.1080/10803548.2021.1901433)（Martínez Rojas 等 2021，IJOSE） | 西班牙建筑工人事故关联规则分析 | 单国单行业，非 ESAW 跨国构成 |
| [Work-related head injury and industry sectors in Finland: causes and circumstances](https://doi.org/10.1007/s00420-022-01950-9)（Heimonen 等 2023，IACEH） | 芬兰工伤性头部损伤的原因与情形 | 单国，且聚焦头部损伤与原因，非跨国接触方式构成 |
| [Causation of Severe and Fatal Accidents in the Manufacturing Sector](https://doi.org/10.1080/10803548.2013.11076999)（Carrillo-Castrillo、Rubio-Romero、Onieva 2013，IJOSE） | 制造业严重与致死事故的原因分析 | 单国单部门，不做跨国接触方式构成 |
| [Health and safety at work in Europe (1999-2007). A statistical portrait](https://doi.org/10.2785/38630)（Steinbuka 等 2010，Eurostat 出版物） | 欧洲 1999–2007 年工作安全统计概览 | 年代早，总体统计画像，非接触方式跨国构成与严重度配对 |
| [An Overview of Cleaning Agents’ Health Hazards and Occupational Injuries and Diseases Attributed to Them in Sweden](https://doi.org/10.1093/annweh/wxac006)（Kathare 等 2022，Annals of Work Exposures and Health） | 瑞典清洁剂相关职业伤害与疾病 | 单国化学暴露主题，非全部接触方式 |
| [Occupational accident analysis according to professionals of different construction phases using association rules](https://doi.org/10.1016/j.ssci.2021.105457)（Trillo-Cabello 等 2021，Safety Science） | 西班牙建筑不同阶段事故关联规则 | 单国单行业 |
| [Accidents at work 2004](http://www.doria.fi/handle/10024/160858)（芬兰官方统计） | 芬兰 2004 年事故年度统计 | 单国旧年份统计 |

## 3. 查新判定

- 直接同题未检出：七组检索式在 OpenAlex、Crossref、Europe PMC 与 PubMed 可返回范围内均未检出 ESAW 行政数据按接触方式、31 国、致死与非致死双口径的跨国构成比较论文。
- 官方产品存在邻近内容，但口径不同：Statistics Explained 的 Accidents at work - statistics on causes and circumstances 在 Contact mode of injury 一节以 2023 年 EU 合计口径给出接触方式构成，并按 5 个 NACE 部门给出部门份额，Figure 8 只在建筑部门撞击静止物这一项给出部分国家数值。该文未给 31 国全经济口径的接触方式分布、国家间离散、2014–2024 年变化与同国致死减非致死配对差，本篇须在引言与讨论中正面引用并说明增量，避免被审稿人视为重复官方描述。
- 与在投论文的区分：IH-2026-0592-OA 用 Phase III 的 deviation 维度做致死事故的事故前偏差经过，主样本 22 国。本篇用同一 Phase III 系列中的 modinj 维度做致伤瞬间的接触方式，覆盖致死与非致死两种严重度，主指标为接触方式构成份额、同国致死减非致死配对差与 2014 至 2024 年变化，变量、数据集（hsw_ph3_08 对 hsw_ph3_06）与问题均不重合。其余在投 ESAW 稿中，IH-2026-0596-OA 用受伤部位，IH-2026-0594-OA 用 ISCO 职业大类，IH-2026-0593-OA 用缺勤时长，IH-2026-0589-OA 用总体发生率趋同，IH-2026-0590-OA 用企业规模，IH-2026-0591-OA 用年龄梯度，维度与时段均不同。
- 新颖性缺口定位：现有研究要么是单国单行业的接触方式或原因分析，要么是 Eurostat 的 EU 合计描述，缺少 31 国跨国接触方式构成分布、国家间离散、2020 年等断点年份约束下的稳健比较、同国致死与非致死的配对差，以及 2014 至 2024 年期间的变化。
- 检索缺口如实记录：检索式 A 的 Crossref 限流，检索式 E 的 OpenAlex 抓取失败，Semantic Scholar 本轮未返回，Google Scholar 与 arXiv 本轮未跑。写作阶段补检，不在方法中宣称全库穷尽。

## 4. 阶段性结论

GO（有条件）：直接同题未检出，官方统计产品为 EU 合计与部门口径，可在引言中引用并区分。进入阶段 2 建立 `阶段2-Eurostat接触方式/`，产出数据字典与分析计划，并把前置核查的约束写入分析计划：九类接触方式合计为主分母并报告未分类残差份额，主样本设残差≤20% 或覆盖≥0.80 门槛并逐步报告样本收缩，2024 年 D_GE4 有效 29 国与 FAT 有效 28 国须与门槛筛选后的国家数并列报告，FAT 主分析用 TOTAL≥20 起并做 ≥10 与 ≥30 与 ≥50 起及跨年合并的敏感性，b 旗标年份（2017、2019、2020、2022、2023）在趋势分析中单列或剔除，主配对用无旗标的 2014 与 2024 两年，补逐国年 Table S1、按国家整群的 bootstrap 区间与以国家为单元的配对检验。

## 5. 下一步

阶段 2：落数据字典（hsw_ph3_08 维度、31 国代码、CMI10 至 CMI90 各类定义、九类合计分母、残差份额与覆盖比口径、b 旗标定义）与分析计划（主表约 5 张、图约 4 幅、敏感性清单），复用本轮缓存不再重复拉全量原始数据。
