> **Submission version (v0.2).** Prepared for Industrial Health, 24 December 2026. Unstructured abstract (199 words), 6 keywords, Industrial Health section headings, numeric citations in order of first citation, 6 tables, 4 figure legends, 3 Industrial Health self-citations and supplementary Table S1. Descriptive ecological analysis of published aggregate statistics with country-level paired comparisons; no causal claims.

# Contact-mode composition of recorded non-fatal and fatal occupational accidents in 31 European countries, 2014–2024: a descriptive ecological analysis

**Running title:** CONTACT-MODE COMPOSITION OF WORK ACCIDENTS

**Authors and affiliations:** Chengxuan WANG1), School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

---

## Abstract

Cross-country information on the contact mode of occupational injuries is limited. We analysed Eurostat European Statistics on Accidents at Work data (hsw_ph3_08, NACE TOTAL) for 31 countries, 2014–2024. Shares of nine contact-mode categories used the officially reported total as the main denominator, restricted to country-years with residual share at most 20% and no break flags, and fatal accidents also required at least 20 accidents. Two outcomes were pre-specified. The main sample comprised 264 non-fatal (D_GE4) and 194 fatal (FAT) country-years in 29 and 26 countries, and 26 and 19 countries in 2024. In 2024, median D_GE4 shares were 30.73% for impact with a stationary object and 16.48% for contact with sharp or rough material, and median FAT shares were 28.00% for impact with a stationary object, 25.00% for being struck by a moving object and 18.56% for being trapped or crushed. In 16 paired country-years, the FAT share exceeded the D_GE4 share by 13.24 percentage points for being struck by a moving object (16 of 16 pairs). In 25 paired countries, the D_GE4 share of impact with a stationary object rose by 2.80 points (19 of 25). Results were consistent with the nine-category denominator. Contact-mode composition differed by severity.

**Key words:** Occupational injuries, Accidents at work, Contact mode, Injury mechanism, Severity, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. How the injury was produced at the moment of contact with the agent, surface or person is recorded routinely in national surveillance systems and is directly relevant to prevention, yet comparable cross-country descriptions of the contact mode of injury are scarce.

National occupational injury statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents causing at least four completed calendar days of absence and fatal accidents, and includes the contact mode of injury (the manner in which the victim came into contact with the object or person that caused the injury) according to a standard nine-category classification [2,3]. Eurostat publishes aggregate ESAW tables by contact mode and severity for 31 countries from 2014 onward [2]. The official Statistics Explained product on accidents at work by causes and circumstances presents the contact-mode composition of non-fatal and fatal accidents at European Union level for 2023 and by five sectors of economic activity [4]; it reports physical or mental stress as the leading non-fatal category at EU level and being struck by a moving object as the leading fatal category, but does not describe the distribution across countries, the dispersion between countries, changes over time, or the contrast between fatal and non-fatal composition within the same country-year.

Existing studies of injury mechanism or contact pattern come from single-country, sector or clinical settings. Analyses of ESAW data have profiled accident characteristics in construction sites [5], and studies of severe and fatal accidents in manufacturing [6] and of precursors of occupational accidents in Spain [7] describe the events preceding the injury. Association-rule analyses of construction workers in Spain have characterised accident patterns by nationality and by construction phase [8,9], and a Finnish study has described the causes and circumstances of work-related head injuries by industry [10]. National descriptive studies have reported non-fatal occupational accidents in Brunei Darussalam [11], injury patterns among automobile repair workers [12] and risk factors for occupational accidents in agricultural enterprises in Japan [13]. These studies describe single countries, sectors or clinical samples, while a cross-country description of the contact-mode composition of recorded fatal and non-fatal accidents in Europe has not been reported.

Measurement features of ESAW limit direct comparison of counts across countries. The reliability and validity of ESAW variable coding have been questioned [14], under-reporting of non-fatal injuries varies with employment conditions [15], and cross-country differences in accident rates have been related to economic and working conditions [16,17]. The unclassified residual and small fatal accident counts in some countries also constrain what composition shares can be calculated.

The present study describes the contact-mode composition of recorded occupational injuries in 31 European countries during 2014–2024. It asked: (i) what share of recorded non-fatal and fatal accidents involved each contact-mode category in 2024; (ii) how the composition changed between 2014 and 2024 within countries; (iii) whether the fatal and non-fatal contact-mode profiles differed within the same country-year; and (iv) how the composition was sensitive to completeness thresholds, minimum fatal counts, break-in-series flags and the choice of denominator. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_ph3_08` (Accidents at work by sex, age, severity, NACE Rev. 2 activity and contact mode of injury; DOI 10.2908/HSW_PH3_08), last updated on October 21, 2026 [2]. Definitions and recording rules follow the ESAW summary methodology [3]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 24, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The queries used counts in `unit = NR`, sex fixed to total (`sex = T`), age fixed to total (`age = TOTAL`) and the overall activity aggregate (`nace_r2 = TOTAL`), and two severity categories: non-fatal accidents with at least four completed calendar days of absence (`D_GE4`) and fatal accidents (`FAT`); the dataset contains no all-severity total and no sex or age stratification was available at the requested totals. The contact-mode dimension (`modinj`) has ten categories: contact with electric voltage, temperature or hazardous substances (CMI10), drowning, burial or engulfment (CMI20), impact with a stationary object (CMI30), being struck by a moving object (CMI40), contact with sharp or rough material (CMI50), being trapped or crushed (CMI60), physical or mental stress (CMI70), bite or kick (CMI80), other contact modes (CMI90) and total (`TOTAL`). There is no unknown category; modes not assigned to CMI10–CMI90 are reflected in the residual between the nine-category sum and the reported total.

For each contact-mode category $c$ among the nine categories (CMI10–CMI90), the main share was calculated with the officially reported total (`TOTAL`) as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{N_{\text{TOTAL}}}$$

The nine-category sum as denominator was retained as a sensitivity analysis:

$$\text{Share}^{9}_{c} = \frac{N_{c}}{\sum_{k \in \{\text{CMI10},\ldots,\text{CMI90}\}} N_{k}}$$

Secondary indicators were the residual share (one minus the nine-category sum divided by `TOTAL`), the coverage ratio (nine-category sum divided by `TOTAL`), the absolute counts of the reported total and of the nine-category sum, and the within-country-year difference between the FAT share and the D_GE4 share for each category. All country-year counts and shares, including exclusions and flag status, are provided in Table S1 (341 country-years).

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its nine-category sum was greater than zero. Country-years with a reported total but a nine-category sum of zero (all counts outside the nine categories) were excluded from share calculations.

The main sample was restricted to valid country-years with a residual share of at most 0.20 and without break-in-series flags (`b`). The main sample for fatal accidents additionally required a minimum of 20 fatal accidents (`TOTAL`) in the country-year. 2014 was the first year of the dataset and 2024 the latest available year, and 2014 and 2024 were used as the paired comparison years. Country-years with `b` flags and the year 2020 were reported separately, and alternative thresholds were examined as sensitivity analyses.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), with the number of country-years contributing (n). Annual medians were tabulated for 2014–2024. Countries with qualifying data in both 2014 and 2024 were compared as a paired set, and the median within-country difference, its quartiles, the number of countries with an increase or decrease, and its bootstrap 95% confidence interval (CI) were reported.

Two primary outcomes were pre-specified before estimation: P1, the within-country-year difference between the FAT share and the D_GE4 share for being struck by a moving object (CMI40) in 2024; and P2, the within-country paired change in the D_GE4 share of impact with a stationary object (CMI30) between 2014 and 2024. All other category-specific estimates were treated as exploratory, and within each family of nine category tests the Benjamini–Hochberg q value is reported alongside the unadjusted p value.

Within-country-year differences between the FAT share and the D_GE4 share were calculated for country-years in which both severity categories met the main-sample criteria, and the median difference, quartiles, the number of country-years with a higher FAT share and its bootstrap 95% CI were reported, pooled and for 2024. Because the 183 pooled pairs were drawn from 25 countries, pooled inferential tests used the country mean as the unit of analysis, and the confidence interval was obtained by a country-cluster bootstrap that resampled countries with replacement (2,000 replicates, seed 20261223). Confidence intervals for 2024 medians and median differences were obtained by a country-cluster bootstrap that resampled countries with replacement within year (2,000 replicates, seed 20261223); the same replicates were used for the non-fatal and fatal series.

Paired changes and paired differences were additionally tested at the country level with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation procedure (20,000 draws, two-sided, for both the mean and the median difference) and the sign test (two-sided). For the trend analysis, an ordinary least-squares slope of the annual share on year was estimated within each country with at least five main-sample years, and the median slope, the implied ten-year change and the number of countries with a positive slope were reported; slopes were compared across countries with the Wilcoxon signed-rank test. Sensitivity analyses covered the minimum fatal count threshold (0, 10, 20, 30, 50 and 100 fatal accidents), the residual share threshold (10%, 20%, 30%, 50% and 100%), inclusion of all country-years with `b` flags, reporting of 2020 separately, and calculation with the nine-category sum as the denominator. The European Union aggregate for EU-27 member states was computed from the published counts as a same-denominator benchmark. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid contact-mode distribution were included; no a priori sample size or power calculation was performed. The main sample included 264 non-fatal country-years in 29 countries and 194 fatal country-years in 26 countries; in 2024, it included 26 countries for D_GE4 and 19 countries for FAT. Potential sources of bias include differences between national reporting systems in the recording and classification of the contact mode, the share of accidents outside the nine categories, break-in-series flags, small fatal accident counts, changes in reporting practice over time, and ecological confounding by industry and employment structure. The query covered the whole economy (`nace_r2 = TOTAL`), so differences between countries in the sectoral composition of employment and of recorded accidents cannot be separated from differences in contact-mode composition. Missing values were not imputed. The study is reported in line with the STROBE statement [18].

---

## 3. RESULTS

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 11 years = 341 potential cells. A D_GE4 total was reported in 335 country-years and a FAT total in 335; the nine contact-mode categories summed to more than zero in 318 country-years for D_GE4 and 316 for FAT, yielding a valid contact-mode composition. Country-years with a reported total but a nine-category sum of zero were excluded (Czechia and Iceland in 2014 for both severity categories; Czechia for both severity categories and Ireland for FAT in 2024).

Table 1 summarises coverage and data quality. For D_GE4, the coverage ratio had a median of 0.9900 (Q1 0.9460; Q3 0.9981) and was at least 0.95 in 73.43% of country-years with a reported total. For FAT, the median coverage ratio was 0.9808 (Q1 0.8718; Q3 1.0000) and coverage was at least 0.95 in 62.69% of country-years. The residual share had a median of 1.00% (Q3 5.39%) for D_GE4, with 87.76% of country-years at or below 20%, and a median of 1.92% (Q3 12.20%) for FAT, with 80.60% at or below 20%.

Among the 2024 main-sample countries, the reported D_GE4 total had a median of 17,948.5 accidents (minimum 1,320 in Cyprus; maximum 761,309 in Germany), the nine-category sum a median of 17,791.5 and the residual a median of 54.0 accidents (median residual share 0.76%). The corresponding 2024 FAT total had a median of 55.0 accidents (minimum 25; maximum 830), the nine-category sum a median of 55.0 and the residual a median of 1.0 accident (median residual share 0.75%). Country-specific counts and shares for all 341 country-years are given in Table S1.

A break-in-series flag was present in 36 country-years: 29 countries in 2020, three in 2017, two in 2023 and one each in 2019 and 2022. Across the 30 countries reporting a FAT total in 2024, the country-level FAT count had a median of 40 fatal accidents and a minimum of 4; fewer than 10 fatal accidents were recorded in four countries, fewer than 20 in six, fewer than 30 in 11 and fewer than 50 in 17.

In 2024, the D_GE4 main sample excluded four countries with a reported total: Czechia reported no count in the nine categories, and France (30.67%), Norway (83.53%) and Portugal (27.32%) had residual shares above 20%, leaving 26 countries; the United Kingdom reported no total from 2019 onward. For FAT in 2024, Czechia and Ireland reported no count in the nine categories (Ireland reported 29 fatal accidents all outside the nine categories), three countries had residual shares above 20% (Croatia 60.42%, Italy 45.23% and Slovakia 28.00%) and six countries had fewer than 20 fatal accidents (Cyprus 5, Estonia 14, Iceland 5, Luxembourg 4, Malta 4 and Slovenia 13), leaving a main sample of 19 countries.

### 3.2 Contact-mode composition in 2024

Table 2 shows the 2024 cross-section with the reported total as denominator. In the main sample, the median D_GE4 share was 30.73% (Q1 27.58; Q3 35.63; bootstrap 95% CI 28.66–35.46) for impact with a stationary object (CMI30), 16.48% (10.91–21.52; CI 11.30–21.03) for contact with sharp or rough material (CMI50), 16.24% (8.87–20.21; CI 9.25–20.18) for physical or mental stress (CMI70), 14.67% (12.93–17.41; CI 13.31–17.37) for being struck by a moving object (CMI40), 8.54% (6.27–9.94; CI 7.25–9.51) for being trapped or crushed (CMI60), 3.04% (2.06–3.47; CI 2.49–3.41) for bite or kick (CMI80), 2.67% (2.29–2.98; CI 2.47–2.96) for contact with electric voltage, temperature or hazardous substances (CMI10), 1.06% (0.09–4.21; CI 0.16–3.74) for other contact modes (CMI90) and 0.06% (0.03–0.12; CI 0.04–0.11) for drowning, burial or engulfment (CMI20). Among all 29 valid countries, the corresponding medians were 29.97% for CMI30, 16.57% for CMI70, 15.04% for CMI50 and 14.13% for CMI40, consistent with the main sample.

For fatal accidents in 2024, the main-sample median share was 28.00% (Q1 22.50; Q3 29.09; bootstrap 95% CI 22.58–29.09) for impact with a stationary object (CMI30), 25.00% (19.17–29.63; CI 20.25–29.63) for being struck by a moving object (CMI40), 18.56% (11.25–27.50; CI 12.00–27.50) for being trapped or crushed (CMI60), 5.20% (2.50–6.45; CI 2.78–6.45) for drowning, burial or engulfment (CMI20), 4.00% (2.78–8.00; CI 3.05–8.00) for contact with electric voltage, temperature or hazardous substances (CMI10), 3.60% (0–9.68; CI 0–9.68) for other contact modes (CMI90), 1.25% (0–2.78; CI 0–2.78) for contact with sharp or rough material (CMI50), 0.00% (0–2.53; CI 0–2.53) for physical or mental stress (CMI70) and 0.00% (0–1.33; CI 0–1.33) for bite or kick (CMI80). Among all 28 valid countries, the 2024 medians were 28.00% for CMI30, 25.00% for CMI40 and 14.84% for CMI60; among the 22 valid countries with at least 20 fatal accidents, the ordering changed, with being struck by a moving object above impact with a stationary object, so the leading fatal category depends on the selection criteria.

Country-specific D_GE4 shares of impact with a stationary object in 2024 ranged from 20.04% in Hungary, 20.27% in the Netherlands and 22.27% in Belgium to 40.08% in Bulgaria, 50.45% in Greece and 51.61% in Switzerland. For being struck by a moving object, the lowest D_GE4 shares were in Lithuania (6.43%), the Netherlands (7.47%) and Sweden (9.93%), and the highest in Malta (21.21%), Latvia (21.30%) and Cyprus (22.73%). Among the main-sample FAT countries, the lowest shares of being struck by a moving object were in the Netherlands (7.69%), France (12.29%) and Norway (16.00%), and the highest in Poland (34.80%), Latvia (40.00%) and Bulgaria (41.25%); the lowest shares of being trapped or crushed were in Switzerland (1.85%), France (3.73%) and Romania (4.91%), and the highest in Spain (32.59%), Austria (38.84%) and Finland (41.67%).

Across the pooled main sample of 264 D_GE4 country-years in 29 countries, the median share was 28.67% (Q1 23.51; Q3 34.26; bootstrap 95% CI 26.18–32.96) for impact with a stationary object, 16.53% (10.95–23.30; CI 12.84–20.53) for contact with sharp or rough material, 15.42% (12.94–19.41; CI 13.90–17.67) for being struck by a moving object, 15.10% (6.96–21.13; CI 8.91–18.62) for physical or mental stress and 8.29% (6.55–10.19; CI 7.20–9.35) for being trapped or crushed. Across the 194 FAT country-years in 26 countries, the median share was 28.71% (Q1 20.00; Q3 36.71; CI 24.26–34.06) for being struck by a moving object, 22.82% (17.28–29.86; CI 19.67–27.36) for impact with a stationary object and 16.87% (10.88–25.81; CI 13.17–22.50) for being trapped or crushed.

### 3.3 Annual medians and paired 2014–2024 comparisons

Table 3 shows the annual contact-mode composition in the main sample. For D_GE4, the median share of impact with a stationary object (CMI30) was 27.45% (n = 27) in 2014 and 30.73% (n = 26) in 2024, the share of being struck by a moving object (CMI40) was 16.29% and 14.67%, the share of contact with sharp or rough material (CMI50) was 16.54% and 16.48%, and the share of physical or mental stress (CMI70) was 13.78% and 16.24%. For FAT, the median share of impact with a stationary object was 20.00% (n = 21) in 2014 and 28.00% (n = 19) in 2024, the share of being struck by a moving object was 28.85% and 25.00%, and the share of being trapped or crushed was 16.22% and 18.56%. In 2020, 29 of 31 country-years carried a `b` flag and only one country per severity category remained in the main sample, so the 2020 row is shown for completeness only.

Table 4 shows the paired within-country change between 2014 and 2024. Among the 25 paired countries for D_GE4, the pre-specified change in impact with a stationary object was +2.80 percentage points (Q1 0.44; Q3 4.63; bootstrap 95% CI 0.58–4.51), with 19 countries increasing and 6 decreasing (Wilcoxon p = 0.0008; permutation median p = 0.0002; sign test p = 0.0146; BH q = 0.0072). Being struck by a moving object fell by −1.84 points (Q1 −2.28; Q3 0.33; CI −2.16 to −0.45) in 18 of 25 countries (Wilcoxon p = 0.0080; q = 0.0360). The median change was −0.23 points (8 up, 17 down; p = 0.0230; q = 0.0690) for contact with electric voltage, temperature or hazardous substances, −0.49 points (CI −1.96–1.58; 11 up, 14 down; p = 0.41) for contact with sharp or rough material, −0.46 points (CI −1.23–0.17; 9 up, 16 down; p = 0.18) for being trapped or crushed and −0.17 points (CI −2.32–2.76; 12 up, 13 down; p = 0.95) for physical or mental stress; the remaining categories changed by 0.15 points or less.

Among the 17 paired countries for FAT, the median change was +3.75 percentage points (CI −6.35–10.93) for impact with a stationary object with 11 countries increasing and 6 decreasing (Wilcoxon p = 0.25) and +2.08 points (CI −6.87–4.50; 9 up, 8 down; p = 0.94) for being struck by a moving object. The only category with a confidence interval excluding zero was contact with electric voltage, temperature or hazardous substances at −2.22 points (CI −2.91 to −1.13; 3 up, 14 down; Wilcoxon p = 0.0099; BH q = 0.0891), and no fatal category had a q value below 0.05.

In the annual within-country slope analysis, the D_GE4 share of impact with a stationary object increased by a median of 0.271 percentage points per year (implied ten-year change +2.71; 22 of 27 countries increasing; Wilcoxon p = 0.0025; BH q = 0.0112) and the share of being struck by a moving object decreased by 0.144 points per year (ten-year −1.44; 8 of 27 increasing; p = 0.0019; q = 0.0112). No other D_GE4 category slope had a q value below 0.05. For FAT, no category slope had a q value below 0.05: the largest median changes were +0.374 percentage points per year for impact with a stationary object (14 of 20 increasing; p = 0.0674; q = 0.2241) and −0.139 points per year for drowning, burial or engulfment (3 of 20 increasing; p = 0.0070; q = 0.0630).

### 3.4 Fatal versus non-fatal contact-mode profile within country-years

Table 5 shows the within-country-year difference between the FAT share and the D_GE4 share. Across the pooled main sample of 183 paired country-years in 25 countries, the median difference was +13.67 percentage points (Q1 7.29; Q3 20.34; country-cluster bootstrap 95% CI 10.86–16.97) for being struck by a moving object with a higher FAT share in 171 of 183 pairs, +8.28 points (1.87–17.14; CI 3.99–13.46) for being trapped or crushed with 148 of 183 pairs, +4.25 points (2.08–7.45; CI 2.99–5.39) for drowning, burial or engulfment with 153 of 170 pairs, and +2.70 points (0.57–5.68; CI 1.40–4.53) for contact with electric voltage, temperature or hazardous substances with 150 of 183 pairs. In the opposite direction, the median difference was −12.74 points (Q1 −17.39; Q3 −7.82; CI −15.77 to −9.05) for contact with sharp or rough material with 3 of 183 pairs higher, −13.48 points (−20.35 to −6.50; CI −18.24 to −7.54) for physical or mental stress with 0 of 180 pairs higher, and −5.66 points (−13.24 to 2.02; CI −11.04 to −1.04) for impact with a stationary object with 59 of 183 pairs higher. The remaining categories showed small differences: −1.53 points for bite or kick (43 of 183 pairs higher) and −0.05 points for other contact modes (68 of 166 pairs higher). With the country mean as the unit of analysis, the differences were significant for being struck by a moving object, being trapped or crushed, contact with sharp or rough material, physical or mental stress, drowning, burial or engulfment, contact with electric voltage, temperature or hazardous substances and bite or kick (all p ≤ 0.0002; all q ≤ 0.0003); for impact with a stationary object the Wilcoxon and permutation tests gave p = 0.0230 and p = 0.0234 and the sign test p = 0.11.

In 2024, 16 paired country-years met the main-sample criteria for both severity categories. The pre-specified difference for being struck by a moving object was +13.24 percentage points (Q1 6.94; Q3 15.33; CI 9.06–15.33), with 16 of 16 pairs showing a higher FAT share (Wilcoxon p = 0.0004; permutation median p = 0.0051; BH q = 0.0012). The FAT share exceeded the D_GE4 share by 8.62 points (CI 2.13–19.38; 14 of 16; p = 0.0032; q = 0.0057) for being trapped or crushed, by 4.75 points (CI 2.74–6.22; 14 of 15 pairs higher; p = 0.0008; q = 0.0018) for drowning, burial or engulfment, by 2.03 points (CI 0.52–5.51; 14 of 16; p = 0.0038; q = 0.0057) for contact with electric voltage, temperature or hazardous substances and was lower by 13.62 points (CI −17.34 to −9.80; 0 of 16; p = 0.0004; q = 0.0012) for contact with sharp or rough material, by 13.98 points (CI −17.83 to −9.07; 0 of 16; p = 0.0004; q = 0.0012) for physical or mental stress, by 3.80 points (CI −11.33–1.18; 5 of 16; p = 0.0879; q = 0.0989) for impact with a stationary object and by 1.67 points (CI −3.27 to −0.67; 3 of 16; p = 0.0084; q = 0.0108) for bite or kick.

### 3.5 Sensitivity analyses and benchmarks

Table 6 shows the sensitivity analyses. The primary analysis used the reported total as denominator; with the nine-category sum as the alternative denominator, the 2024 D_GE4 median share of impact with a stationary object was 31.39% versus 30.73%, of physical or mental stress 16.47% versus 16.24%, and of contact with sharp or rough material 16.56% versus 16.48%; the 2024 FAT medians were 25.00% versus 25.00% for being struck by a moving object, 28.00% versus 28.00% for impact with a stationary object and 18.93% versus 18.56% for being trapped or crushed. The paired change in D_GE4 impact with a stationary object was +2.80 points under both denominators, the pooled FAT minus D_GE4 difference for being struck by a moving object was +13.97 versus +13.67 points, and its 2024 value was +14.04 versus +13.24 points. The direction and ranking of the leading categories were unchanged.

With a minimum fatal count from 0 to 100 accidents, the pooled main-sample median share of being struck by a moving object ranged from 27.50% to 32.88% (n from 241 down to 65) and that of impact with a stationary object from 23.97% to 24.44%; in 2024, the median share of being struck by a moving object ranged from 23.88% to 25.00% and that of impact with a stationary object from 28.00% to 28.75%, with impact with a stationary object above being struck by a moving object throughout.

Across residual share thresholds from 10% to 100%, the pooled D_GE4 median share of impact with a stationary object ranged from 28.19% to 28.95% and the pooled FAT median share of being struck by a moving object from 26.85% to 30.28%; in 2024, the D_GE4 median share of impact with a stationary object ranged from 29.97% to 31.24% and the FAT median share of being struck by a moving object from 25.00% to 26.56%; the direction of the leading categories was unchanged. Including all `b`-flagged country-years changed the pooled D_GE4 median share of impact with a stationary object from 28.67% (n = 264) to 28.57% (n = 294) and the pooled FAT median share of being struck by a moving object from 28.71% (n = 194) to 28.22% (n = 217); no country-year in 2024 carried a `b` flag, so the 2024 values were unchanged.

In 2020, reported separately, the median D_GE4 shares were 27.88% for impact with a stationary object, 14.72% for being struck by a moving object, 14.64% for contact with sharp or rough material and 13.85% for physical or mental stress (28 countries), and the median FAT shares were 26.10% for being struck by a moving object, 25.39% for impact with a stationary object and 16.71% for being trapped or crushed (20 countries).

For the EU-27 aggregate in 2024, the residual share was 11.90% for D_GE4 and 16.10% for FAT (542 of 3,367 fatal accidents). With the reported total as denominator, the EU-27 D_GE4 shares were 23.67% for impact with a stationary object, 23.90% for physical or mental stress and 14.09% for contact with sharp or rough material; with the nine-category denominator they were 26.86%, 27.13% and 15.99%. For FAT, the EU-27 shares with the reported total were 22.69% for being struck by a moving object, 21.21% for impact with a stationary object, 13.87% for being trapped or crushed and 10.42% for other contact modes; with the nine-category denominator they were 27.04%, 25.27%, 16.53% and 12.42%. In 2023, the EU-27 D_GE4 share of impact with a stationary object was 26.55% (24.00% with the reported total) and the FAT share of being struck by a moving object was 27.91% (23.72%). The EU-27 aggregate differs from the unweighted country median: in 2024 the EU-27 D_GE4 share of physical or mental stress was 23.90% with the reported total compared with a country median of 16.24%, while the country median for impact with a stationary object (30.73%) exceeded the EU-27 share (23.67%).

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the contact-mode composition of recorded occupational injuries differed by severity. In 2024, non-fatal accidents were concentrated in impact with a stationary object (median 30.73% of the reported total), contact with sharp or rough material (16.48%) and physical or mental stress (16.24%), with being struck by a moving object accounting for 14.67%. Fatal accidents were concentrated in impact with a stationary object (28.00%), being struck by a moving object (25.00%) and being trapped or crushed (18.56%). Within the same country-year, the pre-specified fatal profile exceeded the non-fatal profile by 13.24 percentage points for being struck by a moving object, with all 16 paired country-years in the same direction, and the pooled difference was 13.67 points across 183 pairs; being trapped or crushed was higher by 8.28 points and contact with sharp or rough material and physical or mental stress were lower by about 13 points. Between 2014 and 2024 the non-fatal share of impact with a stationary object rose by 2.80 percentage points in 19 of 25 paired countries and the share of being struck by a moving object fell by 1.84 points in 18 of 25; country-level annual slopes reproduced both directions, whereas the fatal composition showed no consistent change.

The official EU-27 description for 2023 reported physical or mental stress as the leading non-fatal contact mode (24.7%), followed by impact with a stationary object (24.0%), contact with sharp or rough material (14.5%) and being struck by a moving object (13.0%) at EU level, and being struck by a moving object (23.8%), impact with a stationary object (21.4%) and being trapped or crushed (13.8%) for fatal accidents [4]. Our EU-27 aggregate for 2023 with the reported total as denominator reproduced these published shares closely (physical or mental stress 24.69%, impact with a stationary object 24.00%, contact with sharp or rough material 14.50% and being struck by a moving object 12.98%). The present analysis extends that product by quantifying the country-level distribution and its dispersion, by describing changes between 2014 and 2024, and by pairing fatal and non-fatal composition within the same country-year. The EU aggregate differs from the unweighted country median: in 2024 the EU-27 non-fatal share of physical or mental stress was 23.90% with the reported total compared with a country median of 16.24%, reflecting the weighting of large countries in the aggregate, the countries contributing in each year, and the residual share, which was 11.90% in the EU-27 non-fatal aggregate.

The fatal and non-fatal profiles were contrasted most strongly for being struck by a moving object, being trapped or crushed and contact with sharp or rough material. These differences are differences in case composition only. Because these shares are proportions of recorded accidents without an employment denominator, they cannot be read as the risk of a given contact mode per worker; the contrast describes how the mix of contact modes differs between accidents of different severity. The consistency of the direction across 183 paired country-years and across thresholds indicates that it is a robust feature of the recorded data rather than a result of particular selection criteria.

The change in the non-fatal composition between 2014 and 2024 was modest in size and concentrated in two categories: impact with a stationary object rose in 19 of 25 paired countries and being struck by a moving object fell in 18 of 25, and the annual within-country slopes agreed with the endpoint comparison. The corresponding fatal changes had confidence intervals that included zero for every category, so no trend is claimed for fatal accidents. Several explanations are possible and cannot be distinguished with these data. Changes in reporting and coding practice, changes in the industry and employment composition of the covered economy, and genuine changes in the distribution of non-fatal injuries could each produce a shift of this size. The reliability and validity of ESAW variable coding have been questioned [14], under-reporting of non-fatal injuries varies with employment conditions [15], and cross-country differences in accident rates have been linked to economic and working conditions [16,17]. The change should therefore be read as a change in the recorded composition rather than as evidence of a change in injury risk.

Coverage of the contact-mode variable was high for non-fatal accidents and somewhat lower for fatal accidents. The median D_GE4 coverage ratio was 0.9900 and the median residual share 1.00%, yet 12.24% of country-years with a reported total had a residual share above 20% and three countries were excluded from the 2024 D_GE4 main sample on this criterion. For fatal accidents the median coverage ratio was 0.9808 and the median residual share 1.92%; after applying the residual-share criterion and the minimum count of 20 fatal accidents, the 2024 fatal main sample contained 19 countries. The country-level fatal count in 2024 had a median of 40 across reporting countries and was below 20 in six countries, so the fatal composition in those countries is based on small numbers. With a minimum fatal count from 0 to 100, the 2024 median share of being struck by a moving object ranged from 23.88% to 25.00% and the direction of the composition was unchanged. In 2024 the main-sample ordering of the two leading fatal categories was impact with a stationary object (28.00%) above being struck by a moving object (25.00%), whereas among all valid countries with at least 20 fatal accidents the ordering was reversed; the two leading categories should be treated as close in share.

Several aspects of measurement limit what can be concluded. First, contact-mode codes reflect national recording practice, and the residual category was not imputed. Second, the activity scope of the query was the whole economy (`nace_r2 = TOTAL`), so the results cannot be stratified by industry, and differences between countries in sectoral composition, and in the distribution of accidents across sectors, remain ecological confounding that the data cannot separate. Third, the dataset requests sex and age at the total level only, so the composition cannot be described by demographic group. Fourth, the counts have no employment denominator, so shares describe the composition of recorded accidents and not injury risk or incidence per worker. Fifth, the data are published annual aggregates with a small number of qualifying countries in some years, including one country per severity category in 2020 after the break-flag exclusion. Sixth, the fatal and non-fatal definitions refer to deaths within one year and at least four completed calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The contact-mode classification is limited to nine categories and a residual category, and the dataset was queried at the total level for sex and age and for the whole economy, leaving industry and employment composition as unmeasured confounding. Coverage of the contact-mode variable was incomplete in a minority of country-years, the main analysis excluded country-years with a residual share above 20% and those with break-in-series flags, and the fatal analysis required a minimum of 20 fatal accidents. No information on reporting-system quality, employment structure or exposure was included. Two outcomes were pre-specified and the remaining category estimates were exploratory, with Benjamini–Hochberg q values reported; the analysis was not otherwise pre-registered, and STROBE reporting was followed where applicable [18].

### Conclusions

Across 31 European countries in 2014–2024, recorded non-fatal occupational injuries were concentrated in impact with a stationary object, contact with sharp or rough material and physical or mental stress, whereas fatal accidents were concentrated in impact with a stationary object, being struck by a moving object and being trapped or crushed. Within the same country-year, the fatal contact-mode profile differed markedly from the non-fatal profile, and the non-fatal share of impact with a stationary object rose while the share of being struck by a moving object fell between 2014 and 2024. Comparisons of occupational injury by contact mode should report the reported total, the residual share, minimum counts and break-in-series flags on which composition shares rest.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicator hsw_ph3_08); no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW table hsw_ph3_08 (DOI 10.2908/HSW_PH3_08; last updated October 21, 2026) is publicly available from https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026). Analysis scripts, derived country-year datasets (including the full country-year table, Table S1), results, figure-generation code and the exact Eurostat API query definitions (docs/api_queries.md) are publicly available at https://github.com/wangchengxuanjunhui/eurostat-esaw-contact-mode-share. No individual-level data were used.
- **Competing interests:** The author declares no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version.
- **Acknowledgements:** None.
- **Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- **Reporting guideline:** The study is reported in line with the STROBE statement [18]; the completed STROBE checklist is provided as supplementary information.

---

## Tables

### Table 1. Sample construction, completeness of the contact-mode variable and data quality, Eurostat ESAW hsw_ph3_08, 31 countries, 2014–2024

| Item | Value |
|---|---|
| Potential country-years (31 countries × 11 years) | 341 |
| D_GE4 country-years with total count reported | 335 |
| Valid D_GE4 country-years (nine-category sum > 0) | 318 |
| Main D_GE4 country-years (residual share ≤ 0.20, no break flag) | 264 (29 countries) |
| FAT country-years with total count reported | 335 |
| Valid FAT country-years (nine-category sum > 0) | 316 |
| Main FAT country-years (residual share ≤ 0.20, no break flag, ≥ 20 fatal accidents) | 194 (26 countries) |
| D_GE4 coverage ratio (nine-category sum / total), median (Q1–Q3) | 0.9900 (0.9460–0.9981) |
| D_GE4 coverage ratio ≥ 0.95 | 73.43% |
| FAT coverage ratio, median (Q1–Q3) | 0.9808 (0.8718–1.0000) |
| FAT coverage ratio ≥ 0.95 | 62.69% |
| Residual share, D_GE4 median (Q3); share of country-years ≤ 20% | 1.00% (5.39%); 87.76% |
| Residual share, FAT median (Q3); share of country-years ≤ 20% | 1.92% (12.20%); 80.60% |
| Country-years with break-in-series flag (b) | 36 (2020: 29 countries; other years: 7) |
| 2024 FAT count across 30 reporting countries, median (minimum) | 40 (4) fatal accidents |
| 2024 countries with FAT count <10 / <20 / <30 / <50 | 4 / 6 / 11 / 17 |
| 2024 main sample D_GE4 total count, median (minimum–maximum) | 17,948.5 (1,320–761,309) |
| 2024 main sample D_GE4 residual count, median (residual share) | 54.0 (0.76%) |
| 2024 main sample FAT total count, median (minimum–maximum) | 55.0 (25–830) |
| 2024 main sample FAT residual count, median (residual share) | 1.0 (0.75%) |
| 2024 main sample | D_GE4 26 countries; FAT 19 countries |
| Full country-year data | Table S1 (341 country-years) |

Coverage ratio = nine-category sum divided by the severity-specific total count. Residual share = one minus the coverage ratio. Valid country-years = total count reported and nine-category sum > 0. Main sample excludes country-years with a residual share above 20% and country-years with a break-in-series flag; the FAT main sample also requires at least 20 fatal accidents.

### Table 2. Contact-mode composition in 2024, all valid countries and main sample, reported total as denominator

**Panel A. Median (Q1–Q3) share of the nine contact-mode categories**

| Contact-mode category | D_GE4 all valid (n = 29) | D_GE4 main (n = 26) | FAT all valid (n = 28) | FAT main (n = 19) |
|---|---|---|---|---|
| CMI10 Electric voltage, temperature or hazardous substances | 2.60% (2.12–3.15) | 2.67% (2.29–2.98) | 3.85% (2.36–8.00) | 4.00% (2.78–8.00) |
| CMI20 Drowning, burial or engulfment | 0.06% (0.03–0.14) | 0.06% (0.03–0.12) | 3.79% (0.27–6.71) | 5.20% (2.50–6.45) |
| CMI30 Impact with a stationary object | 29.97% (24.24–35.63) | 30.73% (27.58–35.63) | 28.00% (21.63–36.33) | 28.00% (22.50–29.09) |
| CMI40 Struck by a moving object | 14.13% (11.04–17.41) | 14.67% (12.93–17.41) | 25.00% (18.54–29.91) | 25.00% (19.17–29.63) |
| CMI50 Contact with sharp or rough material | 15.04% (10.85–21.52) | 16.48% (10.91–21.52) | 0.66% (0.00–2.81) | 1.25% (0.00–2.78) |
| CMI60 Trapped or crushed | 8.43% (5.80–9.94) | 8.54% (6.27–9.94) | 14.84% (5.27–25.20) | 18.56% (11.25–27.50) |
| CMI70 Physical or mental stress | 16.57% (8.87–20.76) | 16.24% (8.87–20.21) | 0.00% (0.00–2.01) | 0.00% (0.00–2.53) |
| CMI80 Bite or kick | 2.88% (1.91–3.47) | 3.04% (2.06–3.47) | 0.00% (0.00–1.26) | 0.00% (0.00–1.33) |
| CMI90 Other contact modes | 1.03% (0.09–4.40) | 1.06% (0.09–4.21) | 0.41% (0.00–8.67) | 3.60% (0.00–9.68) |

**Panel B. Country-cluster bootstrap 95% confidence intervals for main-sample medians, 2024**

| Contact-mode category | D_GE4 main (n = 26) | FAT main (n = 19) |
|---|---|---|
| CMI10 Electric voltage, temperature or hazardous substances | 2.47–2.96 | 3.05–8.00 |
| CMI20 Drowning, burial or engulfment | 0.04–0.11 | 2.78–6.45 |
| CMI30 Impact with a stationary object | 28.66–35.46 | 22.58–29.09 |
| CMI40 Struck by a moving object | 13.31–17.37 | 20.25–29.63 |
| CMI50 Contact with sharp or rough material | 11.30–21.03 | 0.00–2.78 |
| CMI60 Trapped or crushed | 7.25–9.51 | 12.00–27.50 |
| CMI70 Physical or mental stress | 9.25–20.18 | 0.00–2.53 |
| CMI80 Bite or kick | 2.49–3.41 | 0.00–1.33 |
| CMI90 Other contact modes | 0.16–3.74 | 0.00–9.68 |

**Panel C. Country-specific extremes in the 2024 main sample**

| Category and sample | Lowest three countries | Highest three countries |
|---|---|---|
| D_GE4 CMI30 impact with a stationary object (26 countries) | HU 20.04%, NL 20.27%, BE 22.27% | BG 40.08%, EL 50.45%, CH 51.61% |
| D_GE4 CMI40 struck by a moving object | LT 6.43%, NL 7.47%, SE 9.93% | MT 21.21%, LV 21.30%, CY 22.73% |
| D_GE4 CMI70 physical or mental stress | RO 2.98%, BG 4.73%, CH 5.24% | DK 26.90%, ES 29.68%, NL 40.22% |
| FAT CMI40 struck by a moving object (19 countries) | NL 7.69%, FR 12.29%, NO 16.00% | PL 34.80%, LV 40.00%, BG 41.25% |
| FAT CMI30 impact with a stationary object | NO 8.00%, FR 10.24%, FI 16.67% | CH 38.89%, PT 40.83%, NL 42.31% |
| FAT CMI60 trapped or crushed | CH 1.85%, FR 3.73%, RO 4.91% | ES 32.59%, AT 38.84%, FI 41.67% |

Shares are proportions of the reported total and are not per-worker risks. Country codes: AT Austria, BE Belgium, BG Bulgaria, CH Switzerland, CY Cyprus, DK Denmark, EL Greece, ES Spain, FI Finland, FR France, HU Hungary, LT Lithuania, LV Latvia, NL Netherlands, NO Norway, PL Poland, PT Portugal, RO Romania, SE Sweden.

### Table 3. Annual median contact-mode shares in the main sample, 2014–2024, reported total as denominator

| Year | D_GE4 countries, n | D_GE4 CMI30 | CMI40 | CMI50 | CMI70 | FAT countries, n | FAT CMI40 | CMI30 | CMI60 |
|---|---|---|---|---|---|---|---|---|---|
| 2014 | 27 | 27.45% | 16.29% | 16.54% | 13.78% | 21 | 28.85% | 20.00% | 16.22% |
| 2015 | 27 | 27.62% | 16.15% | 18.03% | 15.14% | 19 | 30.26% | 25.71% | 15.38% |
| 2016 | 28 | 27.30% | 16.16% | 17.96% | 14.77% | 22 | 33.62% | 21.62% | 17.32% |
| 2017 | 26 | 29.59% | 15.71% | 13.78% | 15.08% | 18 | 32.72% | 22.06% | 16.68% |
| 2018 | 26 | 28.73% | 16.75% | 15.49% | 15.44% | 19 | 34.06% | 20.00% | 14.29% |
| 2019 | 25 | 29.40% | 15.17% | 17.35% | 15.65% | 18 | 27.37% | 23.35% | 17.55% |
| 2021 | 27 | 28.19% | 14.45% | 15.68% | 14.12% | 18 | 27.33% | 24.09% | 19.35% |
| 2022 | 26 | 28.58% | 15.06% | 15.37% | 12.79% | 19 | 29.31% | 24.14% | 17.24% |
| 2023 | 25 | 28.50% | 14.99% | 18.06% | 16.54% | 20 | 26.45% | 25.53% | 16.06% |
| 2024 | 26 | 30.73% | 14.67% | 16.48% | 16.24% | 19 | 25.00% | 28.00% | 18.56% |

Main sample: valid country-year, residual share ≤ 0.20 and no break-in-series flag; FAT additionally requires at least 20 fatal accidents. CMI30 impact with a stationary object; CMI40 struck by a moving object; CMI50 contact with sharp or rough material; CMI60 trapped or crushed; CMI70 physical or mental stress. In 2020, 29 of 31 country-years carried a break-in-series flag; the main sample retained one country for D_GE4 (CMI30 31.53%, CMI40 8.97%, CMI50 12.49%, CMI70 21.70%) and one for FAT (CMI40 16.67%, CMI30 25.00%, CMI60 25.00%), so the year is not tabulated as a main-sample year. The 2020 medians reported separately with the residual and minimum-count criteria applied (without the break-flag exclusion) were 27.88% (CMI30) and 14.72% (CMI40) for D_GE4 (28 countries) and 26.10% (CMI40), 25.39% (CMI30) and 16.71% (CMI60) for FAT (20 countries).

### Table 4. Paired within-country change in contact-mode share between 2014 and 2024, main sample, reported total as denominator

**Panel A. Non-fatal accidents (D_GE4), 25 paired countries**

| Contact-mode category | Median change (percentage points) | Q1–Q3 | Bootstrap 95% CI | Countries up / down | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| CMI30 Impact with a stationary object | +2.80 | 0.44–4.63 | 0.58–4.51 | 19 / 6 | 0.0008 | 0.0072 |
| CMI40 Struck by a moving object | −1.84 | −2.28–0.33 | −2.16 to −0.45 | 7 / 18 | 0.0080 | 0.0360 |
| CMI10 Electric voltage, temperature or hazardous substances | −0.23 | −0.42–0.02 | −0.38–0.01 | 8 / 17 | 0.0230 | 0.0690 |
| CMI50 Contact with sharp or rough material | −0.49 | −2.40–1.85 | −1.96–1.58 | 11 / 14 | 0.41 | 0.62 |
| CMI60 Trapped or crushed | −0.46 | −1.42–0.62 | −1.23–0.17 | 9 / 16 | 0.18 | 0.41 |
| CMI70 Physical or mental stress | −0.17 | −2.69–3.11 | −2.32–2.76 | 12 / 13 | 0.95 | 0.95 |
| CMI80 Bite or kick | +0.15 | −0.41–0.96 | −0.30–0.47 | 14 / 11 | 0.56 | 0.63 |
| CMI20 Drowning, burial or engulfment | −0.00 | −0.05–0.02 | −0.05–0.01 | 10 / 13 | 0.39 | 0.62 |
| CMI90 Other contact modes | 0.00 | −0.19–0.48 | −0.13–0.37 | 13 / 11 | 0.53 | 0.63 |

**Panel B. Fatal accidents (FAT), 17 paired countries**

| Contact-mode category | Median change (percentage points) | Q1–Q3 | Bootstrap 95% CI | Countries up / down | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| CMI10 Electric voltage, temperature or hazardous substances | −2.22 | −2.91 to −1.13 | −2.91 to −1.13 | 3 / 14 | 0.0099 | 0.0891 |
| CMI30 Impact with a stationary object | +3.75 | −6.35–10.93 | −6.35–10.93 | 11 / 6 | 0.25 | 0.58 |
| CMI40 Struck by a moving object | +2.08 | −6.87–4.50 | −6.87–4.50 | 9 / 8 | 0.94 | 0.94 |
| CMI60 Trapped or crushed | −0.20 | −3.42–4.79 | −3.42–4.79 | 8 / 9 | 0.91 | 0.94 |
| CMI80 Bite or kick | −0.88 | −1.92–0.00 | −1.92–0.00 | 4 / 12 | 0.0703 | 0.32 |
| CMI20 Drowning, burial or engulfment | −0.08 | −4.20–1.00 | −4.20–1.00 | 6 / 9 | 0.26 | 0.58 |
| CMI50 Contact with sharp or rough material | 0.00 | −1.92–0.79 | −1.92–0.79 | 6 / 7 | 0.51 | 0.76 |
| CMI70 Physical or mental stress | 0.00 | 0.00–1.84 | 0.00–1.84 | 5 / 4 | 0.44 | 0.76 |
| CMI90 Other contact modes | 0.00 | −2.47–2.70 | −2.47–2.70 | 6 / 8 | 0.93 | 0.94 |

Change = share in 2024 minus share in 2014 within the same country; positive values indicate an increase. Paired countries in both years meeting the main-sample criteria. CMI30 in Panel A is the pre-specified primary outcome P2; BH q values control the family of nine category tests. All other estimates are exploratory.

### Table 5. Within-country-year difference between fatal and non-fatal contact-mode shares, main sample, reported total as denominator

**Panel A. Pooled main sample, 183 paired country-years in 25 countries**

| Contact-mode category | Median difference (FAT − D_GE4), percentage points | Q1–Q3 | Country-cluster bootstrap 95% CI | Pairs with higher FAT share | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| CMI40 Struck by a moving object | +13.67 | 7.29–20.34 | 10.86–16.97 | 171 / 183 | <0.0001 | <0.0001 |
| CMI60 Trapped or crushed | +8.28 | 1.87–17.14 | 3.99–13.46 | 148 / 183 | 0.0001 | 0.0002 |
| CMI20 Drowning, burial or engulfment | +4.25 | 2.08–7.45 | 2.99–5.39 | 153 / 170 | <0.0001 | <0.0001 |
| CMI10 Electric voltage, temperature or hazardous substances | +2.70 | 0.57–5.68 | 1.40–4.53 | 150 / 183 | 0.0002 | 0.0003 |
| CMI90 Other contact modes | −0.05 | −1.76–2.40 | −0.41–0.42 | 68 / 166 | 0.90 | 0.90 |
| CMI80 Bite or kick | −1.53 | −3.12 to −0.13 | −2.35 to −0.72 | 43 / 183 | 0.0002 | 0.0003 |
| CMI30 Impact with a stationary object | −5.66 | −13.24–2.02 | −11.04 to −1.04 | 59 / 183 | 0.0230 | 0.0259 |
| CMI50 Contact with sharp or rough material | −12.74 | −17.39 to −7.82 | −15.77 to −9.05 | 3 / 183 | <0.0001 | <0.0001 |
| CMI70 Physical or mental stress | −13.48 | −20.35 to −6.50 | −18.24 to −7.54 | 0 / 180 | <0.0001 | <0.0001 |

**Panel B. 2024, 16 paired country-years**

| Contact-mode category | Median difference (FAT − D_GE4), percentage points | Q1–Q3 | Bootstrap 95% CI | Pairs with higher FAT share | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| CMI40 Struck by a moving object | +13.24 | 6.94–15.33 | 9.06–15.33 | 16 / 16 | 0.0004 | 0.0012 |
| CMI60 Trapped or crushed | +8.62 | 0.34–19.38 | 2.13–19.38 | 14 / 16 | 0.0032 | 0.0057 |
| CMI20 Drowning, burial or engulfment | +4.75 | 2.25–6.22 | 2.74–6.22 | 14 / 15 | 0.0008 | 0.0018 |
| CMI10 Electric voltage, temperature or hazardous substances | +2.03 | 0.36–5.51 | 0.52–5.51 | 14 / 16 | 0.0038 | 0.0057 |
| CMI90 Other contact modes | 0.00 | −0.52–1.83 | −0.30–1.83 | 6 / 12 | 0.24 | 0.24 |
| CMI80 Bite or kick | −1.67 | −3.47 to −0.67 | −3.27 to −0.67 | 3 / 16 | 0.0084 | 0.0108 |
| CMI30 Impact with a stationary object | −3.80 | −12.26–0.23 | −11.33–1.18 | 5 / 16 | 0.0879 | 0.0989 |
| CMI50 Contact with sharp or rough material | −13.62 | −18.04 to −9.80 | −17.34 to −9.80 | 0 / 16 | 0.0004 | 0.0012 |
| CMI70 Physical or mental stress | −13.98 | −18.23 to −9.07 | −17.83 to −9.07 | 0 / 16 | 0.0004 | 0.0012 |

Pairs require both D_GE4 and FAT to meet the main-sample criteria in the same country-year (D_GE4: valid, residual share ≤ 0.20, no break flag; FAT: the same plus ≥ 20 fatal accidents). A positive difference indicates a higher share among fatal accidents. Pooled tests use the country mean as the unit (25 countries); the 2024 tests use 16 country pairs. CMI40 in Panel B is the pre-specified primary outcome P1; BH q values control the family of nine category tests.

### Table 6. Sensitivity analyses and EU-27 benchmark, reported total as primary denominator

**Panel A. Denominator comparison, reported total (primary) versus nine-category sum (sensitivity)**

| Indicator | Reported total | Nine-category sum |
|---|---|---|
| 2024 D_GE4 CMI30 median | 30.73% | 31.39% |
| 2024 D_GE4 CMI70 median | 16.24% | 16.47% |
| 2024 D_GE4 CMI50 median | 16.48% | 16.56% |
| 2024 FAT CMI40 median | 25.00% | 25.00% |
| 2024 FAT CMI30 median | 28.00% | 28.00% |
| 2024 FAT CMI60 median | 18.56% | 18.93% |
| 2014–2024 D_GE4 CMI30 paired change | +2.80 | +2.80 |
| 2014–2024 D_GE4 CMI40 paired change | −1.84 | −2.00 |
| Pooled FAT − D_GE4 CMI40 difference | +13.67 | +13.97 |
| 2024 FAT − D_GE4 CMI40 difference | +13.24 | +14.04 |

**Panel B. Minimum fatal accident count, 2024 and pooled main sample (reported total)**

| Minimum fatal accidents | Pooled country-years, n | Pooled CMI40 median | Pooled CMI30 median | 2024 countries, n | 2024 CMI40 median | 2024 CMI30 median |
|---|---|---|---|---|---|---|
| 0 | 241 | 27.50% | 23.97% | 25 | 25.00% | 28.13% |
| 10 | 219 | 28.57% | 23.46% | 21 | 25.00% | 28.13% |
| 20 | 194 | 28.71% | 22.82% | 19 | 25.00% | 28.00% |
| 30 | 165 | 29.63% | 22.58% | 16 | 25.00% | 28.06% |
| 50 | 103 | 32.88% | 24.44% | 11 | 23.88% | 28.75% |
| 100 | 65 | 31.90% | 23.97% | 7 | 23.88% | 28.16% |

**Panel C. Residual share threshold (reported total)**

| Residual share threshold | D_GE4 pooled country-years, n | D_GE4 pooled CMI30 median | D_GE4 2024 countries, n | D_GE4 2024 CMI30 median | FAT pooled country-years, n | FAT pooled CMI40 median | FAT 2024 countries, n | FAT 2024 CMI40 median |
|---|---|---|---|---|---|---|---|---|
| ≤ 10% | 246 | 28.95% | 24 | 31.24% | 175 | 30.28% | 16 | 26.56% |
| ≤ 20% (main) | 264 | 28.67% | 26 | 30.73% | 194 | 28.71% | 19 | 25.00% |
| ≤ 30% | 277 | 28.43% | 27 | 30.50% | 208 | 28.13% | 20 | 25.00% |
| ≤ 50% | 281 | 28.31% | 28 | 30.23% | 223 | 27.27% | 21 | 25.00% |
| ≤ 100% | 283 | 28.19% | 29 | 29.97% | 232 | 26.85% | 22 | 25.00% |

**Panel D. Break flags, 2020, EU-27 benchmark and nine-category denominator**

| Analysis | Value |
|---|---|
| D_GE4 CMI30, pooled, including all b-flagged country-years (n = 294) | 28.57% |
| D_GE4 CMI30, pooled, main sample (n = 264) | 28.67% |
| FAT CMI40, pooled, including all b-flagged country-years (n = 217) | 28.22% |
| FAT CMI40, pooled, main sample (n = 194) | 28.71% |
| 2020 separately: D_GE4 CMI30 / CMI40 / CMI50 / CMI70 (28 countries) | 27.88% / 14.72% / 14.64% / 13.85% |
| 2020 separately: FAT CMI40 / CMI30 / CMI60 (20 countries) | 26.10% / 25.39% / 16.71% |
| EU-27 aggregate 2023 D_GE4 CMI30, nine-category vs reported total denominator | 26.55% vs 24.00% |
| EU-27 aggregate 2023 FAT CMI40, nine-category vs reported total denominator | 27.91% vs 23.72% |
| EU-27 aggregate 2024 D_GE4 CMI30, nine-category vs reported total denominator | 26.86% vs 23.67% |
| EU-27 aggregate 2024 D_GE4 CMI70, nine-category vs reported total denominator | 27.13% vs 23.90% |
| EU-27 aggregate 2024 FAT CMI40, nine-category vs reported total denominator | 27.04% vs 22.69% |
| EU-27 aggregate 2024 FAT CMI60, nine-category vs reported total denominator | 16.53% vs 13.87% |
| EU-27 aggregate residual share in FAT counts, 2024 | 16.10% (542 / 3,367) |

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_ph3_08 country-years for 31 countries, 2014–2024 (341 potential country-years), 335 country-years with a D_GE4 total and 335 with a FAT total, 318 valid D_GE4 and 316 valid FAT country-years, main-sample selection (residual share ≤ 0.20 and no break-in-series flag; FAT additionally ≥ 20 fatal accidents), and the 2024 main samples (26 countries for D_GE4; 19 countries for FAT).

![Figure 1](figures/Figure1.png)

- **Figure 2.** Annual median contact-mode share with interquartile range and number of countries, 2014–2024, main sample (reported total denominator): D_GE4 impact with a stationary object (CMI30) and struck by a moving object (CMI40), and FAT impact with a stationary object (CMI30) and struck by a moving object (CMI40); 2020 is shown separately.

![Figure 2](figures/Figure2.png)

- **Figure 3.** Country-specific contact-mode share in 2024 (reported total denominator): D_GE4 impact with a stationary object (CMI30) for the 26 main-sample countries and FAT being struck by a moving object (CMI40) for the 19 main-sample countries, ordered by the country-specific share.

![Figure 3](figures/Figure3.png)

- **Figure 4.** Within-country-year difference between FAT and D_GE4 contact-mode shares (FAT minus D_GE4), pooled main sample and 2024, by contact-mode category (reported total denominator).

![Figure 4](figures/Figure4.png)

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82. DOI: 10.5271/sjweh.4132.
2. Eurostat. Accidents at work by sex, age, severity, NACE Rev. 2 activity and contact mode of injury (hsw_ph3_08) [online database]. DOI 10.2908/HSW_PH3_08. https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026).
3. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
4. Eurostat. Accidents at work - statistics on causes and circumstances. Statistics Explained. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances (accessed December 24, 2026).
5. Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health **16**, 4748. DOI: 10.3390/ijerph16234748.
6. Carrillo-Castrillo JA, Rubio-Romero JC, Onieva L (2013) Causation of severe and fatal accidents in the manufacturing sector. Int J Occup Saf Ergon **19**, 423–434. DOI: 10.1080/10803548.2013.11076999.
7. de las Heras-Rosas C, Suárez-Cebador M, Salguero-Caparrós F, Rubio-Romero JC (2025) Analysis of the main components precursors of occupational accidents in the construction industry in Spain (2003–2022). Safety Science **190**, 106902. DOI: 10.1016/j.ssci.2025.106902.
8. Martínez-Rojas M, Soto-Hidalgo JM, Martínez-Aires MD, Rubio-Romero JC (2021) An analysis of occupational accidents involving national and international construction workers in Spain using the association rule technique. Int J Occup Saf Ergon **28**, 1490–1501. DOI: 10.1080/10803548.2021.1901433.
9. Trillo Cabello A, Martínez-Rojas M, Carrillo-Castrillo JA, Rubio-Romero JC (2021) Occupational accident analysis according to professionals of different construction phases using association rules. Safety Science **144**, 105457. DOI: 10.1016/j.ssci.2021.105457.
10. Heimonen A, Nousiainen K, Lassila H, Kaukiainen A (2023) Work-related head injury and industry sectors in Finland: causes and circumstances. Int Arch Occup Environ Health **96**, 577–586. DOI: 10.1007/s00420-022-01950-9.
11. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200. DOI: 10.2486/indhealth.2020-0174.
12. Vyas H, Das S, Mehta S (2011) Occupational injuries in automobile repair workers. Ind Health **49**, 642–651. DOI: 10.2486/indhealth.ms1294.
13. Ichihara G, Matsukawa T, Kitamura F, Yokoyama K (2019) Risk factors for occupational accidents in agricultural enterprises in Japan. Ind Health **57**, 627–636. DOI: 10.2486/indhealth.2017-0218.
14. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79. DOI: 10.1016/j.ssci.2015.05.005.
15. Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, Davis LK, Hemmingsson T, Jönsson J, Håkansta C, Orellana C (2021) Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup Environ Med **79**, 3–9. DOI: 10.1136/oemed-2021-107856.
16. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946. DOI: 10.1080/00036846.2023.2203458.
17. Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost **62**(3). DOI: 10.31306/s.62.3.5.
18. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457. DOI: 10.1016/S0140-6736(07)61602-X.

