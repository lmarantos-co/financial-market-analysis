# Deterministic historical risk calculations on synthetic price indices.
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]

def load_data():
    df=pd.read_csv(ROOT/'data/prices.csv',parse_dates=['date']).set_index('date')
    assert df.index.is_monotonic_increasing and df.index.is_unique
    assert (df>0).all().all() and not df.isna().any().any()
    return df

def run():
    prices=load_data();out=ROOT/'visualizations';out.mkdir(exist_ok=True)
    rets=prices.pct_change().dropna()
    sample_period_return=prices.iloc[-1]/prices.iloc[0]-1
    daily_vol=rets.std(ddof=1)
    ann_vol=daily_vol*np.sqrt(252)
    drawdown=prices/prices.cummax()-1
    max_dd=drawdown.min()
    summary=pd.DataFrame({'period_return_pct':100*sample_period_return,'annualized_vol_pct':100*ann_vol,'max_drawdown_pct':100*max_dd})
    summary.to_csv(ROOT/'reports/risk_metrics.csv',float_format='%.5f')
    fig,ax=plt.subplots(figsize=(9,5));(prices/prices.iloc[0]*100).plot(ax=ax)
    ax.set(title='Simulated indexed asset paths',xlabel='Business date',ylabel='Indexed value (start=100)');fig.tight_layout();fig.savefig(out/'indexed_prices.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,5));ax.scatter(summary.annualized_vol_pct,summary.period_return_pct)
    for name,row in summary.iterrows():ax.annotate(name,(row.annualized_vol_pct,row.period_return_pct),xytext=(4,4),textcoords='offset points')
    ax.set(title='Sample risk versus realized return',xlabel='Annualized volatility (%)',ylabel='Period total return (%)');fig.tight_layout();fig.savefig(out/'risk_return.png',dpi=150);plt.close(fig)
    corr=rets.corr();fig,ax=plt.subplots(figsize=(6,5));im=ax.imshow(corr,vmin=-1,vmax=1,cmap='coolwarm')
    ax.set_xticks(range(len(corr.columns)),corr.columns,rotation=35);ax.set_yticks(range(len(corr)),corr.index)
    for i in range(len(corr)):
        for j in range(len(corr)):ax.text(j,i,f'{corr.iloc[i,j]:.2f}',ha='center',va='center',fontsize=9)
    fig.colorbar(im,ax=ax);ax.set_title('Correlation of synthetic daily returns');fig.tight_layout();fig.savefig(out/'return_correlation.png',dpi=150);plt.close(fig)
    max_vol=ann_vol.idxmax()
    report=f'''# Financial Time Series — Executive Results

**Dataset:** {len(prices)} business days, five fictional normalized assets in 2025. All prices are simulated.

## Metric table

{summary.round(2).to_markdown()}

- Most volatile in this sample: **{max_vol}** ({100*ann_vol[max_vol]:.1f}% annualized).
- Daily returns estimated from percentage change; volatility uses sample standard deviation × sqrt(252).
- Max drawdown uses the running peak of each simulated price path.

## Interpretation and caveats
Historical sample statistics are not forward forecasts. These are synthetic data, so no return, correlation or risk figure here applies to real investments or supports any trading recommendation. Actual performance reporting must verify splits, dividends and transaction costs.
'''
    (ROOT/'reports/results.md').write_text(report,encoding='utf-8')
    print(report)
    return {'observations':len(prices),'assets':len(prices.columns),'highest_volatility_asset':max_vol,'max_annualized_vol_pct':float(100*ann_vol.max())}

if __name__=='__main__':run()
