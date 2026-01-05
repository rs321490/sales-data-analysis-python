import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

# Convert Date to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Create Sales column
df['Sales'] = df['Quantity'] * df['Price']

# Total sales
print("Total Sales:", df['Sales'].sum())

# Monthly sales analysis
df['Month'] = df['Date'].dt.month
monthly_sales = df.groupby('Month')['Sales'].sum()
print(monthly_sales)

# Best-selling product
best_product = df.groupby('Product')['Quantity'].sum().idxmax()
print("Best Selling Product:", best_product)

# Plot monthly sales
monthly_sales.plot(kind='bar')
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.title("Monthly Sales Analysis")
plt.show()