# Retail Sales and Returns Analysis

Analysis of about 1.07 million transaction lines from an online retailer (Dec 2009 to Dec 2011).

![Dashboard](dashboard.png)

## Tools
Python (pandas), PostgreSQL, Docker, SQL, Power BI

## Cleaning
- Removed 34,335 duplicate rows
- Removed rows with zero or negative price
- Kept product codes starting with five digits (drops postage and fees)
- Gave each stock code one description
- Separated sales from returns

## Findings
- Net revenue was £18.93M, with 85.4% from the UK.
- Regency Cakestand was the top product (about £314K net).
- Sales peak in November. Sep–Nov made up 36–38% of each Dec–Nov year.
- Two large orders were cancelled within minutes. Gross sales ranked one as the 4th best product, so I ranked by net revenue.
- Returns were about 2.4% of sales, excluding those two orders.

## Recommendation
Have stock and staff ready by September.

## Data
Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. CC BY 4.0.