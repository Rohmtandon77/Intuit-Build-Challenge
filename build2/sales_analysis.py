import pandas as pd
from datetime import datetime


def load_sales_data(filename):
    
    df = pd.read_csv(filename)
    # Convert Date column to datetime for easier date operations
    df['Date'] = pd.to_datetime(df['Date'])
    # Ensure Amount is float
    df['Amount'] = df['Amount'].astype(float)
    return df


def calculate_total_sales(df):
    
    # Using sum() aggregation - can also use lambda for demonstration
    total = df['Amount'].apply(lambda x: x).sum()
    return total


def sales_by_category(df):
    
    # Using groupby with lambda aggregation
    category_sales = df.groupby('Category').agg({
        'Amount': lambda x: x.sum(),
        'Quantity': lambda x: x.sum()
    })
    return category_sales.to_dict('index')


def top_products(df, n=5):
    
    # Method chaining - stream-like operations
    top = (df.groupby('Product')['Amount']
           .sum()
           .sort_values(ascending=False)
           .head(n))
    return top


def average_transaction_value(df):
    
    # Using lambda with mean aggregation
    avg = df['Amount'].apply(lambda x: x).mean()
    return avg


def sales_by_region(df):
    
    # Using groupby with lambda aggregation
    region_sales = df.groupby('Region').agg({
        'Amount': lambda x: x.sum()
    })
    return region_sales['Amount'].to_dict()


def monthly_sales_trend(df):
    
    # Extract month using lambda (though .dt.month is more efficient, 
    # using lambda to demonstrate functional programming)
    df_with_month = df.copy()
    df_with_month['Month'] = df_with_month['Date'].apply(lambda x: x.strftime('%Y-%m'))
    
    # Group by month and aggregate
    monthly_sales = df_with_month.groupby('Month').agg({
        'Amount': lambda x: x.sum()
    })
    return monthly_sales['Amount'].to_dict()


def high_value_transactions(df, threshold=500):
    
    # Using lambda in filter condition
    high_value = df[df['Amount'].apply(lambda x: x >= threshold)]
    return high_value


def category_performance_analysis(df):
    
    # Multiple aggregations using lambda functions
    performance = df.groupby('Category').agg({
        'Amount': [
            lambda x: x.sum(),      # Total sales
            lambda x: x.mean(),     # Average transaction
            lambda x: x.max(),      # Maximum transaction
            lambda x: x.min(),       # Minimum transaction
            lambda x: x.count()     # Number of transactions
        ],
        'Quantity': lambda x: x.sum()  # Total quantity sold
    })
    
    # Flatten column names
    performance.columns = ['Total_Sales', 'Avg_Transaction', 'Max_Transaction', 
                           'Min_Transaction', 'Transaction_Count', 'Total_Quantity']
    return performance


def product_revenue_analysis(df):

    # Calculate revenue (Amount * Quantity) using lambda
    df_with_revenue = df.copy()
    df_with_revenue['Revenue'] = df_with_revenue.apply(
        lambda row: row['Amount'] * row['Quantity'], 
        axis=1
    )
    
    # Group by product and aggregate revenue
    product_revenue = df_with_revenue.groupby('Product').agg({
        'Revenue': lambda x: x.sum(),
        'Quantity': lambda x: x.sum(),
        'Amount': lambda x: x.mean()  # Average price per unit
    })
    
    product_revenue.columns = ['Total_Revenue', 'Total_Quantity', 'Avg_Price']
    return product_revenue.sort_values('Total_Revenue', ascending=False)


def main():

    # Load sales data
    print("=" * 70)
    print("SALES DATA ANALYSIS - FUNCTIONAL PROGRAMMING DEMONSTRATION")
    print("=" * 70)
    print()
    
    df = load_sales_data('sales_data.csv')
    print(f"Loaded {len(df)} sales records")
    print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print()
    
    # Analysis 1: Total Sales
    print("-" * 70)
    print("1. TOTAL SALES")
    print("-" * 70)
    total_sales = calculate_total_sales(df)
    print(f"Total Sales: ${total_sales:,.2f}")
    print()
    
    # Analysis 2: Sales by Category
    print("-" * 70)
    print("2. SALES BY CATEGORY")
    print("-" * 70)
    category_sales = sales_by_category(df)
    for category, data in category_sales.items():
        print(f"{category}:")
        print(f"  Total Amount: ${data['Amount']:,.2f}")
        print(f"  Total Quantity: {data['Quantity']}")
    print()
    
    # Analysis 3: Top Products
    print("-" * 70)
    print("3. TOP 5 PRODUCTS BY SALES")
    print("-" * 70)
    top_products_result = top_products(df, n=5)
    for product, sales in top_products_result.items():
        print(f"{product}: ${sales:,.2f}")
    print()
    
    # Analysis 4: Average Transaction Value
    print("-" * 70)
    print("4. AVERAGE TRANSACTION VALUE")
    print("-" * 70)
    avg_transaction = average_transaction_value(df)
    print(f"Average Transaction Value: ${avg_transaction:,.2f}")
    print()
    
    # Analysis 5: Sales by Region
    print("-" * 70)
    print("5. SALES BY REGION")
    print("-" * 70)
    region_sales = sales_by_region(df)
    for region, sales in sorted(region_sales.items(), key=lambda x: x[1], reverse=True):
        print(f"{region}: ${sales:,.2f}")
    print()
    
    # Analysis 6: Monthly Sales Trend
    print("-" * 70)
    print("6. MONTHLY SALES TREND")
    print("-" * 70)
    monthly_trend = monthly_sales_trend(df)
    for month, sales in sorted(monthly_trend.items()):
        print(f"{month}: ${sales:,.2f}")
    print()
    
    # Analysis 7: High-Value Transactions
    print("-" * 70)
    print("7. HIGH-VALUE TRANSACTIONS (>= $500)")
    print("-" * 70)
    high_value = high_value_transactions(df, threshold=500)
    print(f"Number of high-value transactions: {len(high_value)}")
    print(f"Total value: ${high_value['Amount'].sum():,.2f}")
    print("\nSample transactions:")
    print(high_value[['Date', 'Product', 'Category', 'Amount', 'Region']].head(10).to_string(index=False))
    print()
    
    # Analysis 8: Category Performance Analysis
    print("-" * 70)
    print("8. CATEGORY PERFORMANCE ANALYSIS")
    print("-" * 70)
    category_performance = category_performance_analysis(df)
    print(category_performance.to_string())
    print()
    
    # Analysis 9: Product Revenue Analysis
    print("-" * 70)
    print("9. PRODUCT REVENUE ANALYSIS (Top 10)")
    print("-" * 70)
    product_revenue = product_revenue_analysis(df)
    print(product_revenue.head(10).to_string())
    print()
    
    print("=" * 70)
    print("ANALYSIS COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    main()

