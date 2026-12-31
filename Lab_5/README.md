# Week 5: Channels and maps (CDB601220)

This week's charts can be neat and still say something wrong. I rebuilt nine of them, found the problem in each, and made better versions.

All data is **synthetic**, made for CDB601220.

## Files
| File | What it does |
|---|---|
| `partA_charts.ipynb` | Nine charts: rebuild, what is lying, redesign |
| `partB_decisions.ipynb` | Bubble sizes, overplotting, scaling and PCA, projections, funnel plot |
| `partC_maps.ipynb` | Count map vs rate map, tested on 5 readers |
| `partC_reader_results.csv` | One row per reader |
| `partD_figures.ipynb` | Bubble chart, parallel coordinates, choropleth |
| `partE_justification.pdf` | One-page written justification |
| `geolib.py`, `vizlib.py` | Course toolkits (not changed) |
| `data/` | CSV and GeoJSON files |

## How to run
```
pip install pandas numpy matplotlib scipy scikit-learn jupyter
jupyter notebook
```
Open each notebook and choose **Run All**. Figures are saved at 300 dpi in `figures/`. I did not use geopandas.

## Main results
- A map of counts was mostly a population map (r = 0.986 for districts, 0.935 for counties).
- The highest district rates are D19, D20, D21. The highest counts are D17, D13, D09.
- My 5 readers kept on average 1 of their 3 counties after the denominator changed.
- The income and case rate link changes from r = -0.31 (24 districts) to r = -0.75 (6 zones).

## Notes
- On newer pandas, `geolib.corr_chain()` gives a read-only error, so `partD_figures.ipynb` has a fallback with the same greedy rule.
- The captions say the boundary year is not given.
