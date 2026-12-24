# Eurostat API queries and retrieval log

Retrieved 24 December 2026 from the Eurostat dissemination API (JSON-stat 2.0):
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<parameters>`

Common parameters in all requests: `format=JSON`, `lang=EN`.

## Dataset

- `hsw_ph3_08` — Accidents at work by sex, age, severity, NACE Rev. 2 activity and contact mode of injury; DOI 10.2908/HSW_PH3_08; data page reports last update 21 October 2026.
  - `nace_r2 = TOTAL` (all economic activities); `unit = NR` (counts); `sex = T`; `age = TOTAL`.
  - `severity` categories returned: `D_GE4` (non-fatal accidents with at least four completed calendar days of absence) and `FAT` (fatal accidents within one year). The table has no all-severity total.
  - `modinj` categories (10): `CMI10` contact with electrical voltage, temperature, hazardous substances – not specified; `CMI20` drowned, buried, enveloped – not specified; `CMI30` horizontal or vertical impact with or against a stationary object (the victim is in motion) – not specified; `CMI40` struck by object in motion, collision with – not specified; `CMI50` contact with sharp, pointed, rough, coarse material agent – not specified; `CMI60` trapped, crushed, etc. – not specified; `CMI70` physical or mental stress – not specified; `CMI80` bite, kick, etc. (animal or human) – not specified; `CMI90` other contacts – modes of injury not listed in this classification; `TOTAL` total. There is no unknown (`UNK`) category.
  - `time = 2014` through `2024` (11 years, as returned by the API); `freq = A` (annual).
  - Geography: the 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK; aggregate codes (e.g. EU27_2020) are returned by the API (34 geo categories in total) and excluded in the analysis.

## Request 1 — main accident counts (cache: `hsw_ph3_08_NR_all.json`)

- Dataset: `hsw_ph3_08`
- Parameters: `unit=NR`, `sex=T`, `age=TOTAL`, `nace_r2=TOTAL` (no explicit `geo`, `time`, `severity` or `modinj` filter; all years and all geographies are returned and the 31 country codes are selected in the analysis).
- Used by: `code/stage1_contact_check.py` (metadata, coverage ratio, contact-mode shares, flags), and reused offline by `code/build_contact_panel.py`, `code/revise_v02_total.py` and `code/make_figures_v02.py`.
- Resulting dimensions: `freq=1`, `modinj=10`, `severity=2`, `nace_r2=1`, `sex=1`, `age=1`, `unit=1`, `geo=34`, `time=11`.

## Flag handling

- Break-in-series (`b`) flags in the main NR query: 36 distinct country-years carry a `b` flag (710 country status cells; 22 further aggregate status cells). The flagged country-years by year are 2017: 3, 2019: 1, 2020: 29, 2022: 1 and 2023: 2. The 2020 flag affects 29 countries and is the largest single-year break.
- In the main sample, all country-years carrying a `b` flag are excluded, together with country-years whose residual share (one minus the nine-category sum divided by the reported total) exceeds 20% and, for fatal accidents, country-years with fewer than 20 fatal accidents. Table S1 records the exclusion reason for every country-year.
- Sensitivity analyses report the main estimates with the `b`-flagged years retained or removed and list 2020 separately, because the 2020 break coincides with the COVID-19 pandemic year.

## Data-quality notes

- For non-fatal accidents the nine-category sum covers a median 99.00% of the reported total (Q1 94.60%, Q3 99.81%) and is at least 95% in 73.43% of country-years with a reported total; the residual share has a median 1.00% (Q3 5.39%) and is at most 20% in 87.76% of country-years.
- For fatal accidents the nine-category sum covers a median 98.08% of the reported total (Q1 87.18%, Q3 100.00%) and is at least 95% in 62.69% of country-years; the residual share has a median 1.92% (Q3 12.20%) and is at most 20% in 80.60% of country-years.
- In 2024, four non-fatal country-years with a reported total were excluded from the main non-fatal sample: Czechia reported no count in the nine categories, and France (30.67%), Norway (83.53%) and Portugal (27.32%) had residual shares above 20%, leaving 26 countries; the United Kingdom reported no total from 2019 onward. For fatal accidents in 2024, Czechia and Ireland reported no count in the nine categories, three countries had residual shares above 20% (Croatia 60.42%, Italy 45.23% and Slovakia 28.00%) and six countries had fewer than 20 fatal accidents (Cyprus 5, Estonia 14, Iceland 5, Luxembourg 4, Malta 4 and Slovenia 13), leaving 19 countries.
- The European Union aggregate for EU-27 member states in 2024 had a residual share of 11.90% for non-fatal accidents (330,975 of 2,780,969) and 16.10% for fatal accidents (542 of 3,367); the EU-27 non-fatal share of impact with a stationary object was 23.67% with the reported-total denominator and 26.86% with the nine-category denominator.
