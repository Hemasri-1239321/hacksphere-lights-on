# Lights On: Hostel Electricity Forecasting Challenge

Forecast the hourly electricity use of 34 hostel blocks for the next 61 days, when a power cut costs 3 times more than extra power.

Narina HemaSri designed this problem for HackSphere, the hackathon of the Data Science and AI Club at Aayam XI, NIT Agartala. The full statement is in [problem_statement.pdf](problem_statement.pdf).

## The metric: Blackout-Weighted Error (BWE)

If a campus books too little power, the hostel goes dark. If it books too much, some money is wasted. So the two mistakes don't cost the same.

| Real use | Forecast | Mistake | Cost |
|---|---|---|---|
| 100 kWh | 90 kWh | 10 too low | 3 × 10 = 30 |
| 100 kWh | 110 kWh | 10 too high | 1 × 10 = 10 |

For each block: total cost ÷ total real use. BWE is the average over all blocks × 100, so small and big blocks count equally. Lower is better. The code is in [metric.py](metric.py).

## Baselines

![Scores of the four baselines](scores.png)

| Forecast | BWE | Average error | Hours short |
|---|---|---|---|
| Average of the last 4 weeks | 53.3 | 20.2% | 66% |
| Same hour and weekday last year | 25.2 | 15.1% | 34% |
| LightGBM, normal | 23.6 | **10.3%** | 46% |
| LightGBM, 75th percentile | **22.2** | 11.5% | 33% |

These scores are from the last 61 days of `train.csv`, which the models did not see.

The normal model has the smallest average error, but it doesn't win. With a cost of 3 for running short and 1 for extra power, the cheapest forecast is the 75th percentile, because 3 ÷ (3 + 1) = 0.75. The full steps are in [baseline.ipynb](baseline.ipynb).

## Data

`lights_on_dataset.zip` has three files:

| File | Rows | What it has |
|---|---|---|
| `train.csv` | 521,424 | 5 Jan 2024 to 4 Oct 2025, with the real use (`load_kwh`) |
| `test.csv` | 49,647 | 5 Oct to 4 Dec 2025, without `load_kwh` |
| `sample_submission.csv` | 49,647 | The format to submit |

Each row is one block for one hour, with the weather, the size of the block and a holiday flag. Some sensor values are missing, as in real life. The answers for the test period are not in this repo.

## Run it

```bash
pip install pandas numpy lightgbm matplotlib jupyter
jupyter notebook baseline.ipynb
```

## Data source and licence

The data is adapted from the Building Data Genome Project 2 (Miller et al., Scientific Data 7, 368, 2020). The names were hidden, the values rescaled and the dates shifted. This version is shared under the same licence, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
