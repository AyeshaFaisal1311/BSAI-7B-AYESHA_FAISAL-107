# Task C note

**Message:** Supply is least reliable in Lashkar, Kotla and Mehrabad, about 50 to 51 interruptions per 1,000 households against a national 43.7.

**Reader:** A National Grid Authority board member who has to split the reliability budget.

## My choices and why
- **Denominator: households.** A connection serves a household, so this is fairer than population or area.
- **Figure: map plus sorted bars.** The map shows where, and the bars let small districts be compared properly.
- **Class breaks: Jenks, 5 classes.** It groups similar values together. The edges are printed on the figure.
- **Colour: one hue, light to dark.** The quantity only goes from low to high.
- **Projection: equal-area.** So a district's size on the map is true to its real size.
- **Order: sorted by rate.** The reader does not have to search for the worst.
- **Suppression: none.** All 24 are shown. I checked 95% Poisson limits. The top three are clearly above the national rate, but too close to each other to rank firmly.

## What a raw-count map would have shown
It would point to **Qilabad (D17), Mehrabad (D13) and Zhobara (D24)**, mainly because they have the most households (r = 0.991 between count and households). If money followed that map, **Lashkar (D12) and Kotla (D11)** would lose out, even though their rates are the highest. Qilabad and Zhobara are actually below the national rate.

Only Mehrabad is on both lists. It is large **and** its households are interrupted more often than average.

## Limits
This measures how often supply fails, not how long. The data is synthetic, and I was not told the period the district register covers.
