# Task A decisions

| What | How I detected it | Rule I applied | Rows |
|---|---|---|---|
| Duplicate district code D11 | duplicated() on code | Dropped the row whose name does not match the map | 1 |
| % sign inside electrification_pct | column loaded as text | Repaired: stripped % and made numeric | 2 |
| Blank electrification_pct | isna() | Kept as missing | 3 |
| Households recorded in thousands (D21) | persons per household about 5,900 | Repaired: multiplied by 1,000 | 1 |
| -1 code in outage_minutes | value check for negatives | Set to missing | 2 |
| Two date formats | regex/format parse, 'date' is text | Parsed both formats explicitly | 174 |
| Duplicate zone-day, identical | duplicated() on all values | Dropped the repeat | 12 |
| Duplicate zone-day, conflicting values | duplicated() on day + zone only | Kept first in file, dropped the other | 3 |
| -1 code in peak_load_mw | minimum of column | Set to missing | 46 |
| Zone-days never reported | compared with a full calendar | Left missing, not filled | 128 |
| cumulative_mwh is a running counter | values only increase | Daily energy = next reading minus this one, only if next day exists | 3046 |
| Meter reading goes down | negative difference | That day's energy set to missing | 1 |
| Total rows mixed with parts | sum of all rows = 200% of total | Removed total rows (checked parts match them first) | 18 |

I repaired a value only when I could say what the true value was (%, D21 households). Everything else unknown is left missing.
