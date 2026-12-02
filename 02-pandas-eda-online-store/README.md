# Project 2: Exploratory Data Analysis of an Online Store (Pandas)

> Personal sample project on **synthetic data** generated for practice (fixed seed). Not client work. Customers are anonymous IDs.

## Problem
A small online store wants to know where revenue comes from, which acquisition channel brings the best customers, how many customers come back, and where returns concentrate.

## Data
`customers.csv` (1,500 customers: signup date, city, acquisition channel) and `orders.csv` (2,328 orders: date, category, price, quantity, payment, returned flag), created by `gen.py`.

## Method
Data checks (missing values, duplicate ids, orphan orders), join customers to orders, revenue = price x quantity, then group-by analysis by category, month, channel, repeat behavior and returns. Charts with Matplotlib.

## Findings (synthetic data, patterns come from the generator)
- Total revenue 189,983 from 2,328 orders by 1,156 ordering customers.
- Electronics gives 40% of revenue.
- Referral customers spend the most per customer (194.7 on average), Search the least (135.9).
- 57% of customers bought more than once.
- Fashion has the highest return rate (12.6%), Books the lowest (4.9%). Wallet payments show a higher return rate (11.4%) than card (6.2%) and cash on delivery (6.6%), worth a closer look with real data.

## Tools
Python, Pandas, Matplotlib, Jupyter.

## Files
`eda_online_store.ipynb` (executed notebook with charts, opens in the GitHub viewer), data CSVs, `gen.py`, `mknb.py`.
