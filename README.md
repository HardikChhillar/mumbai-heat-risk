# Mumbai urban heat and energy risk

Groups building records into map grid cells and scores each cell's heat risk from how densely and in what shape it is built.

## Result
272,471 buildings in 27,789 grid cells.

## Score
| Component | Weight |
|---|---|
| Floor space index | 30% |
| Building density | 25% |
| Morphology | 20% |
| Land use | 15% |
| Exposure | 10% |

## Stack
Python, Pandas, NumPy, Scikit-learn, Matplotlib and Folium.

## Limits
The weights are a modelling choice and are not validated against measured temperatures. The building data is not included, so the notebook will not run without it: it reads `My_District_Data.csv`, one row per building. The counts above are from its saved output and cannot be reproduced from this repository.

Details: [docs/DETAILS.md](docs/DETAILS.md)
