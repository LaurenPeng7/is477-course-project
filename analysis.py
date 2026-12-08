"""Exploratory analysis of country-year food production, inflation and emissions."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', default='data/clean/integrated.csv')
    parser.add_argument('--output', default='results/analysis')
    args = parser.parse_args()
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(args.input).sort_values(['iso3', 'year']).reset_index(drop=True)
    if df.duplicated(['iso3', 'year']).any():
        raise ValueError('Duplicate country-year observations')
    g = df.groupby('iso3')
    consecutive = g.year.diff().eq(1)
    for col, name in [('food_prod_index','production_change_pct'), ('ghg_afs_kt','emissions_change_pct')]:
        df[name] = (100 * (df[col] / g[col].shift(1) - 1)).where(consecutive).replace([np.inf,-np.inf], np.nan)
    df[['iso3','country','year','food_infl_pct','production_change_pct','emissions_change_pct']].to_csv(out/'year_over_year.csv', index=False)
    # Equal-country median, restricted to countries present in every observed year.
    years = df.year.nunique()
    balanced = df[df.iso3.isin(g.year.nunique().loc[lambda s:s.eq(years)].index)]
    cols = ['food_prod_index','cpi_food','ghg_afs_kt']
    base = balanced.groupby('iso3')[cols].transform('first').replace(0,np.nan)
    indexed = balanced[cols].div(base).mul(100).assign(year=balanced.year).groupby('year').median()
    indexed.to_csv(out/'annual_trends.csv')
    ax = indexed.rename(columns=dict(zip(cols,['Food production','Food CPI','GHG emissions']))).plot(figsize=(9,5), marker='o', markersize=3)
    ax.set(ylabel='Median country index (first year = 100)', title=f'Annual trends: {balanced.iso3.nunique()} countries with full coverage')
    plt.tight_layout(); plt.savefig(out/'annual_trends.png',dpi=180); plt.close()
    cols = ['food_prod_index','food_infl_pct','ghg_afs_kt','production_change_pct','emissions_change_pct']
    labels = ['Production index','Food inflation','Emissions level','Production change','Emissions change']
    corr = df[cols].corr(); corr.to_csv(out/'correlation_matrix.csv')
    fig,ax=plt.subplots(figsize=(8,6)); im=ax.imshow(corr,vmin=-1,vmax=1,cmap='coolwarm'); fig.colorbar(im,ax=ax)
    ax.set_xticks(range(len(cols)),labels,rotation=35,ha='right'); ax.set_yticks(range(len(cols)),labels)
    for i in range(len(cols)):
        for j in range(len(cols)): ax.text(j,i,f'{corr.iloc[i,j]:.2f}',ha='center',va='center')
    ax.set_title('Pooled country-year Pearson correlations'); fig.tight_layout(); fig.savefig(out/'correlation_heatmap.png',dpi=180); plt.close(fig)
    predictors=['food_infl_pct','production_change_pct']; names=['Food inflation (%)','Food production change (%)']
    fig,axes=plt.subplots(1,2,figsize=(11,5))
    for ax,col,label in zip(axes,predictors,names):
        p=df[[col,'emissions_change_pct']].dropna(); ax.scatter(p[col],p.emissions_change_pct,s=9,alpha=.25)
        ax.set(xlabel=label,ylabel='Emissions change (%)',title=f'Pearson r = {p.corr().iloc[0,1]:.3f}; n = {len(p)}'); ax.set_xscale('symlog'); ax.set_yscale('symlog')
    fig.suptitle('Annual changes (symmetric log axes to retain extremes)'); fig.tight_layout(); fig.savefig(out/'scatter_plots.png',dpi=180); plt.close(fig)
    rows=[]
    for lag in range(4):
        future=df[['iso3','year','emissions_change_pct']].copy(); future.year -= lag
        paired=df[['iso3','year']+predictors].merge(future,on=['iso3','year'],validate='one_to_one')
        for col in predictors:
            p=paired[[col,'emissions_change_pct']].dropna()
            rows.append({'predictor':col,'lag_years':lag,'pearson':p.corr().iloc[0,1],'spearman':p.corr(method='spearman').iloc[0,1],'n':len(p)})
    lagged=pd.DataFrame(rows); lagged.to_csv(out/'lagged_correlations.csv',index=False)
    ax=lagged.pivot(index='lag_years',columns='predictor',values='pearson').rename(columns=dict(zip(predictors,names))).plot.bar(figsize=(8,5))
    ax.axhline(0,color='black',linewidth=.8); ax.set(ylabel='Pearson correlation',xlabel='Years predictor precedes emissions change',title='Lagged country-year correlations'); plt.tight_layout(); plt.savefig(out/'lagged_correlations.png',dpi=180); plt.close()
    print(f'Analyzed {len(df)} observations across {df.iso3.nunique()} countries. Results: {out}')
    print(lagged.to_string(index=False))

if __name__ == '__main__':
    main()
