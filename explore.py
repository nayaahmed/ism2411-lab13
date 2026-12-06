""" 
REFLECTION

1. Honestly, pandas is way easier than doing it the Lab 12 way. In Lab 12, I had to write loops, make empty dictionaries, and worry about messing up my indentation just to add numbers up. With pandas, it literally takes one line of code to group everything and get totals for 5,000 rows without doing all that extra work. 
2. One thing pandas made easy that would take many clicks in Excel, sorting and grouping all 5,000 orders by region and saving it straight into a new CSV file took like two seconds. Since I want to go into medical sales, if I ever have to look thorugh huge lists of hospital orders or territories, doing this in Excel would take forver with clicking filters, making pivot tables, and copy pasting, whereas here I just hit run and it is done.
"""
import pandas as pd

# Exercise 1: Load it
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Dtypes:\n", df.dtypes)

# Exercise 2: Filter by region
print("\n--- Exercise 2 ---")
south = df[df['region'] == 'South']
print("South row count:", len(south))
print(south.head())

# Exercise 3: Top 5 by revenue 
print("\n--- Exercise 3 ---")
print(df.sort_values('revenue', ascending=False).head(5))

# Exercise 4: Add a derived column
print("\n--- Exercise 4 ---")
df['unit_price'] = (df['revenue'] / df['quantity']).round(2)
print(df.head())

# Exercise 5: Group by region and by product
print("\n--- Exercise 5: Revenue by Region ---")
print(df.groupby('region')['revenue'].sum().sort_values(ascending=False))

print("\n--- Exercise 5: Revenue by Product ---")
print(df.groupby('product')['revenue'].sum().sort_values(ascending=False))

# Exercise 6: Write a regional summary CSV
print("\n--- Exercise 6 ---")
summary = (
    df.groupby('region')
    .agg(orders=('revenue', 'count'), revenue=('revenue', 'sum'))
    .reset_index()
)
summary['revenue'] = summary['revenue'].round(2)
summary.to_csv('data/regional_summary.csv', index=False)

with open('data/regional_summary.csv', mode='r') as file:
    print(file.read())

