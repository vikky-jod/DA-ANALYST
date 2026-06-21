# Coffee Shop Sales Analytics: Power BI Implementation Guide

This guide outlines the steps to create an interactive sales analytics dashboard in Power BI using the provided `coffee_shop_sales.csv` dataset. This project is designed to showcase data analysis skills relevant for a Data Analyst role.

## 1. Data Loading and Preparation

1.  **Open Power BI Desktop**: Launch the application.
2.  **Get Data**: Click on "Get data" from the Home tab.
3.  **Select Text/CSV**: Choose "Text/CSV" as the data source and navigate to the `coffee_shop_sales.csv` file.
4.  **Load Data**: In the preview window, ensure the data looks correct and click "Load".
5.  **Transform Data (Optional but Recommended)**: If any data cleaning or transformation is needed (e.g., changing data types, handling missing values), click "Transform Data" to open Power Query Editor. For this dataset, the data types should be mostly correct, but it's good practice to verify:
    *   `transaction_date`: Date type
    *   `transaction_time`: Time type
    *   `transaction_qty`: Whole Number
    *   `unit_price`: Decimal Number
    *   `total_bill`: Decimal Number

## 2. Data Model

Since `coffee_shop_sales.csv` is a single flat file, a complex data model with multiple tables and relationships is not strictly necessary for this initial setup. However, for more advanced analysis, you might consider creating dimension tables for `Products`, `Stores`, and `Dates` if the dataset were larger or normalized.

For this project, the single table will suffice. Ensure all columns are correctly typed as mentioned in the data preparation step.

## 3. Key DAX Measures

DAX (Data Analysis Expressions) measures are crucial for performing calculations and deriving insights. Here are some essential measures to create:

1.  **Total Sales**:
    ```dax
    Total Sales = SUM(\'coffee_shop_sales\'["total_bill"])
    ```

2.  **Total Quantity Sold**:
    ```dax
    Total Quantity Sold = SUM(\'coffee_shop_sales\'["transaction_qty"])
    ```

3.  **Total Transactions**:
    ```dax
    Total Transactions = DISTINCTCOUNT(\'coffee_shop_sales\'["transaction_id"])
    ```

4.  **Average Order Value**:
    ```dax
    Average Order Value = DIVIDE([Total Sales], [Total Transactions])
    ```

5.  **Sales per Product Category**:
    (This will be implicitly calculated when using `Total Sales` with `product_category` in a visual, but you can also create an explicit measure if needed for specific contexts.)

## 4. Visualization Suggestions

Here are some visualization ideas to build a comprehensive dashboard:

1.  **KPI Cards**: Display `Total Sales`, `Total Quantity Sold`, `Total Transactions`, and `Average Order Value` prominently using Card visuals. These provide an immediate overview of key performance indicators.

2.  **Monthly Sales Trend (Line Chart)**:
    *   **X-axis**: `transaction_date` (set to display by Month/Year)
    *   **Y-axis**: `Total Sales` measure
    *   **Insight**: Shows sales performance over time, identifying trends and seasonality.

3.  **Sales by Product Category (Bar Chart)**:
    *   **Axis**: `product_category`
    *   **Values**: `Total Sales` measure
    *   **Insight**: Highlights which product categories are driving the most revenue.

4.  **Top N Products by Revenue (Bar Chart)**:
    *   **Axis**: `product_detail`
    *   **Values**: `Total Sales` measure
    *   **Filter**: Use a Top N filter on `product_detail` by `Total Sales` to show the top 5 or 10 products.
    *   **Insight**: Identifies best-selling individual products.

5.  **Sales Distribution by Store Location (Donut or Pie Chart)**:
    *   **Legend**: `store_location`
    *   **Values**: `Total Sales` measure
    *   **Insight**: Visualizes the contribution of each store to overall sales.

6.  **Sales by Hour of Day (Bar Chart)**:
    *   **Axis**: Create a new column for `Hour` from `transaction_time` (e.g., `HOUR(coffee_shop_sales[transaction_time])`)
    *   **Values**: `Total Sales` measure
    *   **Insight**: Reveals peak sales hours, useful for staffing and promotions.

## 5. Dashboard Layout and Interactivity

*   **Layout**: Arrange KPIs at the top, followed by trend charts, and then categorical breakdowns. Ensure a clean and intuitive flow.
*   **Slicers**: Add slicers for `transaction_date` (e.g., by year, quarter, month), `store_location`, and `product_category` to allow users to filter the data dynamically.
*   **Interactivity**: Ensure all visuals interact with each other. When a user clicks on a category in one chart, other charts should update to reflect the selection.
*   **Theming**: Use a consistent color scheme, perhaps inspired by coffee shop aesthetics (e.g., browns, creams, greens).

## Conclusion

This Power BI dashboard provides a robust framework for analyzing coffee shop sales data. By leveraging DAX measures and various visualizations, a data analyst can uncover key insights into sales performance, product popularity, store effectiveness, and customer purchasing patterns. This project serves as an excellent demonstration of practical Power BI skills for any data analyst portfolio.
