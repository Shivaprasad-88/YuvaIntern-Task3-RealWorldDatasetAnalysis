# Yuva Intern Task 3 — Real-World Dataset Analysis

**Project:** Global Development Indicators: Life Expectancy, GDP per Capita and Population (1952–2007)

This project analyses the Gapminder country-year dataset distributed through Plotly Express. It includes 1,704 observations, 142 countries, five continents and benchmark years from 1952 to 2007.

## Files
- `Task3_Real_World_Dataset_Analysis_Report.docx` — formatted report
- `gapminder_dataset.csv` — dataset
- `analysis.py` — reproducible analysis and chart generation script
- `Task3_Analysis.ipynb` — Jupyter notebook
- `charts/` — visualizations
- `requirements.txt` — Python dependencies

## Run
```bash
pip install -r requirements.txt
python analysis.py
```

## Findings
Mean life expectancy across all observations is approximately 59.47 years. GDP per capita and life expectancy have a positive Pearson correlation of approximately 0.584. These are descriptive associations, not causal findings.

## Method and limitations
The analysis uses Pandas, NumPy and Matplotlib for data checks, descriptive statistics, grouped comparisons, correlation, a simple exploratory linear fit and visualizations. Country-year observations are repeated over time, and country-level averages conceal within-country variation. Correlation does not establish causation.