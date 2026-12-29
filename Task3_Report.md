# Task 3 — Real-World Dataset Analysis Report

## Project title
Global Development Indicators: Life Expectancy, GDP per Capita and Population (1952–2007)

## Dataset and objective
This project analyses the Gapminder country-year dataset distributed through the Plotly Express sample-data collection. The dataset contains 1,704 observations representing 142 countries across five continents and 12 benchmark years from 1952 to 2007. The objective is to explore life expectancy, population and GDP per capita, assess data quality, identify trends and communicate evidence-based interpretations.

## Methodology
The data were loaded and inspected using Pandas. The analysis checked the dataset dimensions, data types, missing values and exact duplicate records. Numeric measures were summarized using descriptive statistics. Grouped analysis compared average life expectancy and economic indicators across continents and benchmark years. Matplotlib visualizations included a time-series line chart, continent-wise trend lines, a GDP-per-capita versus life-expectancy scatter plot and a continent comparison chart. Pearson correlation and a simple least-squares fit were used as exploratory summaries.

## Key findings
The dataset contains 1,704 rows and has no missing cells or exact duplicate rows. Mean life expectancy across all country-year observations is approximately 59.47 years. The Pearson correlation between GDP per capita and life expectancy is approximately 0.584, indicating a positive association in the pooled observations. Life expectancy generally increases over the observed period, although the trajectories and levels differ across continents.

## Interpretation and limitations
The results are descriptive, not causal. Country-year records repeat the same countries over time and should not be treated as independent observations. National averages also conceal within-country inequalities. GDP per capita is strongly skewed, so the scatter plot uses a logarithmic horizontal axis. A deeper analysis could incorporate education, healthcare access, sanitation and inequality indicators and use panel-data methods.

## Conclusion
The project demonstrates the end-to-end workflow of selecting a real-world dataset, exploring its structure, checking data quality, preparing variables, performing exploratory analysis, creating visualizations and communicating findings with appropriate limitations.
