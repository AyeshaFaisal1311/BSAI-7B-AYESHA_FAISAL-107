# Task A: decisions

| What | How I found it | Rule | Rows |
|---|---|---|---|
| Extra row D00 'Qilabad Capital Territory' | code not in the map; total population too high | Dropped: it may be accurate, but it is not one of the 24 districts and must not be summed | 1 |
| Codes typed as 'd13' and 'D 20' | 22 of 24 codes matched the map | Removed spaces, made upper case | 2 |
| boardings_annual typed in thousands (D05, D15, D23) | under 1 boarding per resident per year | Multiplied by 1,000 (total then agrees with the route table within 700) | 3 |
| fare_concession_pct stored as a fraction | values below 1 in a percent column | Multiplied by 100 | 4 |
| road_km = -1 | a length cannot be negative | Set to missing (the true value is unknown) | 2 |
| BRT written three ways | value_counts() showed 6 mode labels | Renamed all to 'BRT' | 3 |
| punctuality_pct = 999 | a percentage above 100 | Set to missing | 3 |
| cost_recovery_pct = 0.0 used as a code | exact zero while the next lowest is 8.4 | Set to missing | 2 |
| Two date formats | 385 dates look like 99/99/9999; some days are above 12 | Parsed these as day/month/year | 385 |
| Rows submitted twice (Bus, May 2026) | same date and mode, identical figures | Kept one copy | 30 |
| More trips on time than trips operated | trips_on_time > trips_operated | trips_on_time set to missing and the row left out of punctuality only; boardings kept (they look normal) | 7 |
| Days that nobody filed | full calendar of 548 days x 4 modes compared with the rows | Left missing, never zero; charts use the average per filed day | 63 slots |
| September 2026 is incomplete (two modes stop filing) | only 18 of 36 slots filed from 22 Sep | Kept in the clean file, left out of monthly and quarterly comparisons (window ends 31 Aug 2026) | 102 |
| 'All tickets' subtotal filed as a ticket type | summing every row gives exactly 200% | Removed after checking that they equal the sum of the parts | 72 |
