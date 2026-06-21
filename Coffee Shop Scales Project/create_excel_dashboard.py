import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from openpyxl import Workbook
from openpyxl.drawing.image import Image
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.styles import Font, Alignment, PatternFill
import os

# Load data
df = pd.read_csv('coffee_shop_sales.csv')
df['transaction_date'] = pd.to_datetime(df['transaction_date'])
df['month'] = df['transaction_date'].dt.strftime('%Y-%m')

# Create plots for the dashboard
os.makedirs('plots', exist_ok=True)
sns.set_style("whitegrid")

# 1. Sales Trend by Month
plt.figure(figsize=(10, 5))
sales_trend = df.groupby('month')['total_bill'].sum().reset_index()
sns.lineplot(data=sales_trend, x='month', y='total_bill', marker='o', color='#4E342E')
plt.title('Monthly Sales Trend', fontsize=14, fontweight='bold')
plt.ylabel('Total Sales ($)')
plt.savefig('plots/sales_trend.png')
plt.close()

# 2. Sales by Product Category
plt.figure(figsize=(10, 5))
cat_sales = df.groupby('product_category')['total_bill'].sum().sort_values(ascending=False).reset_index()
sns.barplot(data=cat_sales, x='product_category', y='total_bill', palette='viridis')
plt.title('Sales by Category', fontsize=14, fontweight='bold')
plt.ylabel('Total Sales ($)')
plt.savefig('plots/category_sales.png')
plt.close()

# 3. Top 5 Products
plt.figure(figsize=(10, 5))
top_products = df.groupby('product_detail')['total_bill'].sum().sort_values(ascending=False).head(5).reset_index()
sns.barplot(data=top_products, x='total_bill', y='product_detail', palette='magma')
plt.title('Top 5 Products by Revenue', fontsize=14, fontweight='bold')
plt.xlabel('Total Sales ($)')
plt.savefig('plots/top_products.png')
plt.close()

# 4. Sales by Store Location
plt.figure(figsize=(8, 8))
store_sales = df.groupby('store_location')['total_bill'].sum()
plt.pie(store_sales, labels=store_sales.index, autopct='%1.1f%%', colors=['#A1887F', '#8D6E63', '#6D4C41'])
plt.title('Sales Distribution by Store', fontsize=14, fontweight='bold')
plt.savefig('plots/store_sales.png')
plt.close()

# Create Excel Workbook
wb = Workbook()

# --- Sheet 1: Dashboard ---
ws_dash = wb.active
ws_dash.title = "Executive Dashboard"

# Header
ws_dash['B2'] = "Coffee Shop Sales Analytics Dashboard"
ws_dash['B2'].font = Font(size=20, bold=True, color="FFFFFF")
ws_dash['B2'].alignment = Alignment(horizontal="center")
ws_dash.merge_cells('B2:K3')
for cell in ws_dash['B2:K3'][0]:
    cell.fill = PatternFill(start_color="4E342E", end_color="4E342E", fill_type="solid")

# KPIs
kpis = {
    "Total Revenue": f"${df['total_bill'].sum():,.2f}",
    "Total Transactions": f"{len(df):,}",
    "Avg. Order Value": f"${df['total_bill'].mean():,.2f}",
    "Total Units Sold": f"{df['transaction_qty'].sum():,}"
}

col_idx = 2
for label, value in kpis.items():
    ws_dash.cell(row=5, column=col_idx, value=label).font = Font(bold=True)
    ws_dash.cell(row=6, column=col_idx, value=value).font = Font(size=14)
    col_idx += 2

# Add Images
img_trend = Image('plots/sales_trend.png')
ws_dash.add_image(img_trend, 'B8')

img_cat = Image('plots/category_sales.png')
ws_dash.add_image(img_cat, 'B25')

img_top = Image('plots/top_products.png')
ws_dash.add_image(img_top, 'H8')

img_store = Image('plots/store_sales.png')
ws_dash.add_image(img_store, 'H25')

# --- Sheet 2: Raw Data ---
ws_data = wb.create_sheet("Raw Data")
for r in dataframe_to_rows(df, index=False, header=True):
    ws_data.append(r)

# Save Workbook
wb.save("Coffee_Shop_Analytics_Dashboard.xlsx")
print("Excel dashboard created: Coffee_Shop_Analytics_Dashboard.xlsx")
