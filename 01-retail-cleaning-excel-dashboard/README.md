# Project 1: Cleaning a Messy Sales Export and Building an Excel Dashboard

> Personal sample project on **synthetic data** I generated for practice (fixed random seed). It is not client work, and no real customers, companies or results are involved.

![Dashboard preview](dashboard_preview.svg)

## Problem
Sales exports are rarely ready for analysis. This project takes a deliberately messy retail export (4,660 rows) and turns it into a trusted dataset and a one-page dashboard that answers: how much did we sell, when, where, and in which channel?

## Data
`raw_sales_synthetic.csv`: order id, date, category, product, city, channel, unit price, quantity, discount. Problems added on purpose: duplicate rows, three date formats, inconsistent city capitalization and spaces, city typos, prices stored as text with "$", missing channel and quantity, negative quantities.

## Method
1. Removed 160 exact duplicate rows.
2. Parsed three date formats into one date type.
3. Trimmed and standardized city and category text, fixed two city typos.
4. Converted prices from text to numbers.
5. Marked 150 missing channels as "Unknown" (kept the sales, flagged the gap).
6. Removed 12 negative-quantity rows and 90 rows with missing quantity (revenue cannot be computed).
7. Calculated revenue = price x quantity x (1 - discount).
8. Built the Excel dashboard with KPI cards and four charts.

Result: 4,660 raw rows to 4,398 clean rows. Every step is counted in the `Cleaning Log` sheet.

## Findings (on this synthetic data)
- Total revenue: $374,743 across 4,398 orders, average order value $85.21.
- Revenue peaks in December ($45.9K) and Nov-Dec together give 24% of the year. The synthetic data was built with a holiday uplift, and the analysis recovers it.
- Electronics is the top category (33% of revenue). Cairo is the top city.
- Online is the largest channel (49%), then Store (34%) and Phone (14%). 3% of revenue has no channel recorded, a data-collection gap worth fixing at the source.

## Tools
Excel (XlsxWriter output with native charts), Python, Pandas, Matplotlib.

## Files
- `retail_sales_dashboard.xlsx`: Dashboard, Clean Data, Raw Data, Cleaning Log (rebuild with `python clean_and_build.py`)
- `generate_data.py`: creates the synthetic raw data
- `clean_and_build.py`: cleaning and dashboard build
- `dashboard_preview.svg`: image of the dashboard charts

Note: the large generated files (`raw_sales_synthetic.csv`, `clean_sales.csv`, the Excel workbook) are not stored in this repository. Run `python generate_data.py` then `python clean_and_build.py` to recreate them.
