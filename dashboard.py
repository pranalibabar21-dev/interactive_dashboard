
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Sales Trend
sales_trend = df.groupby('Date')['Total_Sales'].sum()
plt.plot(sales_trend.index, sales_trend.values)
plt.title('Sales Trend Over Time')
plt.show()

# Product Performance
product_sales = df.groupby('Product')['Total_Sales'].sum()
plt.bar(product_sales.index, product_sales.values)
plt.title('Product Performance')
plt.show()

# Heatmap
pivot_table = df.pivot_table(values='Total_Sales', index='Region', columns='Product', aggfunc='sum')
sns.heatmap(pivot_table, annot=True, fmt='.0f')
plt.title('Sales Heatmap')
plt.show()

# Interactive Plotly Dashboard
fig = px.line(df, x='Date', y='Total_Sales', color='Product')
fig.show()
