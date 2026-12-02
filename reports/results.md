# Financial Time Series — Executive Results

**Dataset:** 252 business days, five fictional normalized assets in 2025. All prices are simulated.

## Metric table

|         |   period_return_pct |   annualized_vol_pct |   max_drawdown_pct |
|:--------|--------------------:|---------------------:|-------------------:|
| Asset_A |              -13.84 |                20.21 |             -23.87 |
| Asset_B |                0.15 |                12.57 |             -11.24 |
| Asset_C |              -10.36 |                28.43 |             -35.48 |
| Asset_D |               -4.5  |                 9.45 |             -13.59 |
| Asset_E |              -35.05 |                22.42 |             -37.15 |

- Most volatile in this sample: **Asset_C** (28.4% annualized).
- Daily returns estimated from percentage change; volatility uses sample standard deviation × sqrt(252).
- Max drawdown uses the running peak of each simulated price path.

## Interpretation and caveats
Historical sample statistics are not forward forecasts. These are synthetic data, so no return, correlation or risk figure here applies to real investments or supports any trading recommendation. Actual performance reporting must verify splits, dividends and transaction costs.
