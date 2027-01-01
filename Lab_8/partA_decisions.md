# Task A decisions

| what | detected by | rule applied | affected |
|---|---|---|---|
| district_code case/space | value_counts | remove spaces, upper-case | 656 |
| register code case/space | reading the file | same rule on both sides of the join | 2 |
| register roll-up row D00 | 25 rows for 24 districts; no polygon | drop: not a district, would inflate population | 1 |
| district_name spellings | 62 spellings for 24 districts | take the name from the register by code | 1127 |
| sex spellings | value_counts | strip, lower-case, map synonyms | 2115 |
| smoking spellings | value_counts | strip, lower-case, map synonyms | 1861 |
| diet_quality spellings | value_counts | strip, lower-case, map synonyms | 521 |
| insurance 'N/A' | literal read vs default read_csv | keep as its own category 'not_recorded' ('none' means uninsured) | 338 |
| assay_counts_raw stored as text | dtype audit | remove thousands separator, cast to number | 9300 |
| two date formats | '/' pattern | parse each with its own explicit format | 533 |
| hba1c -1 code | code_scan | set blank | 265 |
| vitamin D 9999 code | code_scan | set blank | 100 |
| ferritin -9 code | code_scan | set blank | 74 |
| age 0 / 999 | range audit (adult screening) | set blank | 57 |
| negative vitd_ngml | has_negative flag | a concentration cannot be negative: blank | 16 |
| negative hdl_mgdl | has_negative flag | a concentration cannot be negative: blank | 1 |
| negative ldl_calc_mgdl | has_negative flag | a concentration cannot be negative: blank | 12 |
| bmi outside 12-70 | range audit | set blank | 44 |
| sbp 0, or diastolic >= systolic | cross-column check | cannot tell which is wrong: blank | 62 |
| dbp in an impossible pair | cross-column check | set blank | 50 |
| age_band disagrees with age_years | recompute band | age_years wins; keep filed band when age is blank | 159 |
| unknown batch_id | anti-join to lab_batches | keep the patient, flag batch_known=False | 135 |
| constant panel_version | constant_columns | drop column: carries no information | 1 |
| consent_flag = 0 | constant_columns | KEEP rows and column; Ministry must confirm these may be used | 6 |
| derived columns (glucose_mmol, ldl_calc, egfr) | twin_columns + identities | keep in file, exclude from modelling/PCA | 3 |
| byte-identical rows | DataFrame.duplicated | keep one copy | 240 |
| repeated patient_id, rows disagree | duplicate_report | keep latest visit_date | 60 |
| lab_batches repeated row | duplicate_report | drop exact copy | 1 |
| machine label spellings | value_counts | one spelling per model (6 labels -> 4) | 2 |
| calibration after the last visit | date range vs visits | likely a year typo, but unproven: blank and ask the lab | 1 |

Not applied: `offset_units` in lab_batches. No data dictionary says which assay or sign it refers to, so no result was adjusted.
