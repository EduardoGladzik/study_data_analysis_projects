import pandas as pd
import matplotlib.pyplot as plt

# 1. load CSV data
# the 'parse_dates' parameter tells pandas which columns should be parsed as dates.
# here, we want the 'data' column to be interpreted as datetime objects.
df = pd.read_csv('dataframe.csv', parse_dates=['date'])

# the 'dtypes' attribute of a DataFrame shows the data type of each column.
# this is useful to verify that columns like 'date' have been correctly parsed as datetime objects.
# the last line 'dtype: object' indicates that the data type of the output Series (which lists the data types of each DataFrame column) is 'object'. In pandas, a Series can hold any data type, so its dtype is often 'object' when it contains mixed types or non-numeric data.
print('-' * 40)
print("Data types of each column:\n")
print(df.dtypes)

# capitalize the column headers and center-align all columns for the first 5 rows
# Take the first 5 rows of the DataFrame and make a copy to avoid modifying the original data.
head_df = df.head().copy()
head_df.columns = [col.capitalize() for col in head_df.columns]
print('-' * 40)
print("First 5 rows of the DataFrame:\n")
print(head_df.to_string(index=False, col_space=10, justify='center'))

# 2. calc total monthly sales
df['month'] = df['date'].dt.to_period('M')
monthly_sales = df.copy()
monthly_sales = df.groupby('month').agg({'month': 'first', 'quantity': 'sum', 'price': 'sum'})
monthly_sales.columns = [col.capitalize() for col in monthly_sales.columns]
print('-' * 40)
print("Monthly sales:\n")
print(monthly_sales.to_string(index=False, col_space=10, justify='center'))

# 3. determine the most sold product and the most profitable product
# Using .iloc[pos], we select a row at a specified position 'pos'.
# This avoids the warning that can occur with idxmax()[0] when the result is a scalar and not a label,
# or when chained indexing is ambiguous. iloc always selects by integer position, so it's unambiguous and safe.
product_quantity_df = df.copy()
product_quantity_df = df.groupby('product').agg({'product': 'first', 'quantity': 'sum'})
most_sold_product = product_quantity_df.iloc[[product_quantity_df['quantity'].values.argmax()]]
# the line above uses '.iloc[]' to select the row at the position of the maximum value in the 'quantity' column using '.values.argmax()'.
most_sold_product.columns = [col.capitalize() for col in most_sold_product.columns]
print('-' * 40)
print(f"Most sold product:\n {most_sold_product.to_string(index=False, col_space=10, justify='center')}\n")
product_price_df = df.copy()
product_price_df = df.groupby('product').agg({'product': 'first', 'price': 'sum'}) 
most_profitable_product = product_price_df.iloc[[product_price_df['price'].values.argmax()]]
most_profitable_product.columns = [col.capitalize() for col in most_profitable_product.columns]
print('-' * 40)
print(f"Most profitable product:\n {most_profitable_product.to_string(index=False, col_space=10, justify='center')}\n")

# 4. monthly sales graph
monthly_sales.index = monthly_sales.index.astype(str)
monthly_sales.plot(kind='bar', title='Monthly Sales', xlabel='Month', ylabel='Sales ($)')
plt.tight_layout()
plt.savefig('figures/monthly_sales.png')
plt.show()

# 5. 3 most profitable products graph
most_profitable_products = product_price_df.nlargest(3, 'price')
most_profitable_products.index = most_profitable_products.index.astype(str)
most_profitable_products.plot(kind='bar', title='Most Profitable Products', xlabel='Product', ylabel='Profit ($)')
plt.tight_layout()
plt.savefig('figures/most_profitable_products.png')
plt.show()