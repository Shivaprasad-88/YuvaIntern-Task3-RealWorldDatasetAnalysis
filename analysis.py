"""
Yuva Intern Task 3: Real-World Dataset Analysis
Dataset: Gapminder country-level indicators (1952-2007), distributed in Plotly Express datasets.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "gapminder_dataset.csv")
print("Shape:", df.shape)
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print("\nDescriptive statistics:\n", df[["lifeExp", "pop", "gdpPercap"]].describe())
print("\nContinent summary:\n", df.groupby("continent")[["lifeExp","gdpPercap","pop"]].mean().round(2))
print("\nCorrelation matrix:\n", df[["lifeExp","pop","gdpPercap"]].corr().round(3))

yearly = df.groupby("year").agg(
    average_life_expectancy=("lifeExp","mean"),
    average_gdp_per_capita=("gdpPercap","mean"),
    total_population=("pop","sum")
)
print("\nYearly trends:\n", yearly.round(2))
print("\nTop life expectancy in 2007:\n",
      df[df.year == 2007].nlargest(10, "lifeExp")[["country","lifeExp","gdpPercap"]])

x, y = df["gdpPercap"].to_numpy(), df["lifeExp"].to_numpy()
slope, intercept = np.polyfit(x, y, 1)
pred = slope*x + intercept
r2 = 1 - ((y-pred)**2).sum()/((y-y.mean())**2).sum()
print(f"\nLinear fit: lifeExp = {intercept:.4f} + {slope:.6f} * gdpPercap; R^2={r2:.3f}")
print("Interpretation: association only; this is not a causal estimate.")

out = ROOT / "charts"
out.mkdir(exist_ok=True)
yearly["average_life_expectancy"].plot(marker="o", title="Average Life Expectancy by Year")
plt.ylabel("Years"); plt.tight_layout(); plt.savefig(out/"life_expectancy_trend.png", dpi=160); plt.close()
for continent, group in df.groupby("continent"):
    s = group.groupby("year")["lifeExp"].mean()
    plt.plot(s.index, s.values, marker="o", label=continent)
plt.title("Life Expectancy Trends by Continent"); plt.xlabel("Year"); plt.ylabel("Years")
plt.legend(); plt.tight_layout(); plt.savefig(out/"continent_life_expectancy.png", dpi=160); plt.close()
plt.scatter(df.gdpPercap, df.lifeExp, alpha=.35)
plt.xscale("log"); plt.xlabel("GDP per capita (log scale)"); plt.ylabel("Life expectancy")
plt.title("GDP per Capita vs Life Expectancy"); plt.tight_layout()
plt.savefig(out/"gdp_life_scatter.png", dpi=160); plt.close()
