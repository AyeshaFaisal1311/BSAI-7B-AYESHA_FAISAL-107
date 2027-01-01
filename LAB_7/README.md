# Week 7: The dashboard (CDB601220)

One screen about punctuality, fares and the next corridor. All data is **synthetic**.
**Requirements:** Python 3.9+, then `pip install pandas numpy matplotlib jupyter`
| File | What it is |
|---|---|
| `partA_clean.ipynb`, `partA_decisions.md` | Audit, fixes and decisions table |
| `clean/` | Cleaned CSVs |
| `partB_charts.ipynb` | Trend, composition, map, relationship |
| `partC_interactive.py`, `partC_default.png`, `partC_contract.md` | Interactive brush and its contract |
| `partD_dashboard.ipynb`, `partD_dashboard.png` | The one screen |
| `partE_note.md` | Note, counterfactual and ethics |

## How to run
```
pip install pandas numpy matplotlib jupyter
```
Run `partA_clean.ipynb` first, then B and D. For Task C: `python partC_interactive.py`.

## Main findings
- The network on-time figure rose 1.73 points, but every mode fell (like-for-like -1.10, mix +2.82).
- Revenue grew faster than journeys because more journeys are on the Metro, not because fares rose.
- Per resident, D12, D21 and D09 use transit the most.

The bonus task (F) is not included.
