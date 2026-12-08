
"""
ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer

Name: Ben

SELF-ASSESSMENT

1. A boolean filter checks whether rows meet a specific condition.
   It returns only rows where the condition is True.

2. df["revenue"] returns a Series (one column).
   df[["revenue"]] returns a DataFrame (a table with one column).
   This matters when an operation requires a DataFrame.

3. Pandas makes it easier and faster to organize, filter, and
   analyze large amounts of data compared to Excel.
"""

import pandas as pd

# EXERCISE 1: Load the CSV

df = pd.read_csv('data/retail_sales.csv')

print("EXERCISE 1")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# EXERCISE 2: Filter by region

print("\nEXERCISE 2")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())


# EXERCISE 3: Top 5 by revenue

print("\nEXERCISE 3")

print(df.sort_values('revenue', ascending=False).head(5))


# EXERCISE 4: Two-condition filter

print("\nEXERCISE 4")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())


# EXERCISE 5: New column

print("\nEXERCISE 5")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())


# EXERCISE 6: Unique values

print("\nEXERCISE 6")

print(df['region'].unique())
print(df['region'].value_counts())


# EXERCISE 7: Select columns

print("\nEXERCISE 7")

selected_df = df[['region', 'product', 'revenue']]

print(selected_df.shape)


# EXERCISE 8: Save

print("\nEXERCISE 8")

df.to_csv('data/explored.csv', index=False)

print("Successfully saved data/explored.csv")
