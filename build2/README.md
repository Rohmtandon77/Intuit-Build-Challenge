# Build 2: Sales Data Analysis with Functional Programming

## Overview

This implementation demonstrates data analysis using functional programming paradigms, stream operations, data aggregation, and lambda expressions. The program reads sales data from a CSV file and performs multiple analytical queries using pandas with an emphasis on functional programming techniques.

## Testing Objectives

- ✅ **Functional programming**: Extensive use of lambda expressions, `.apply()`, `.map()`, and functional transformations
- ✅ **Stream operations**: Method chaining for stream-like data processing
- ✅ **Data aggregation**: Grouping and aggregation operations using `.groupby()` with lambda functions
- ✅ **Lambda expressions**: Used throughout for transformations, filtering, and aggregations

## Requirements

- Python 3.6 or higher
- pandas library: `pip install pandas`

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install pandas
   ```

2. Navigate to the `build2` directory:
   ```bash
   cd build2
   ```

3. Run the analysis:
   ```bash
   python sales_analysis.py
   ```

4. Run unit tests:
   ```bash
   python test_sales_analysis.py
   ```

## Dataset

The `sales_data.csv` file contains 72 sales records with the following columns:
- **Date**: Transaction date (2024-01-15 to 2024-03-12)
- **Product**: Product name (Laptop, Mouse, Keyboard, etc.)
- **Category**: Product category (Electronics, Accessories, Software)
- **Amount**: Sales amount in dollars
- **Quantity**: Number of items sold
- **Region**: Sales region (North, South, East, West)

### Dataset Assumptions

- All amounts are in USD
- Dates are in YYYY-MM-DD format
- Quantities are positive integers
- Products may appear multiple times (aggregated in analysis)

## How It Works

### Architecture

The program uses pandas DataFrames for data manipulation and emphasizes functional programming patterns:

1. **Data Loading**: CSV file is read into a pandas DataFrame
2. **Functional Transformations**: Lambda expressions are used for data transformations
3. **Stream Operations**: Method chaining enables stream-like processing
4. **Aggregations**: Grouping and aggregation using `.groupby()` with lambda functions
5. **Results Display**: All analyses are printed to console

### Key Features

1. **Lambda Expressions**: Used extensively for:
   - Data extraction: `df['Amount'].apply(lambda x: x)`
   - Aggregations: `df.groupby('Category').agg({'Amount': lambda x: x.sum()})`
   - Filtering: `df[df['Amount'].apply(lambda x: x >= threshold)]`
   - Transformations: `df.apply(lambda row: row['Amount'] * row['Quantity'], axis=1)`

2. **Stream Operations**: Method chaining for sequential processing:
   ```python
   df.groupby('Product')['Amount'].sum().sort_values(ascending=False).head(5)
   ```

3. **Data Aggregation**: Multiple aggregation functions with lambda:
   - Sum, mean, max, min, count operations
   - Grouped by category, region, product, month

4. **Functional Programming Patterns**:
   - Map operations: `.apply()`, `.map()`
   - Filter operations: Boolean indexing with lambda
   - Reduce operations: Aggregations with `.groupby()`

### Analysis Functions

1. **Total Sales**: Calculates sum of all sales using lambda
2. **Sales by Category**: Groups and aggregates by category using lambda
3. **Top Products**: Uses method chaining to find top N products
4. **Average Transaction Value**: Calculates mean using lambda
5. **Sales by Region**: Groups and aggregates by region
6. **Monthly Sales Trend**: Extracts month using lambda and groups by month
7. **High-Value Transactions**: Filters transactions using lambda condition
8. **Category Performance**: Multiple aggregations (sum, mean, max, min, count) with lambdas
9. **Product Revenue Analysis**: Calculates revenue using row-wise lambda

## Sample Output

The program outputs detailed analysis results including:
- Total sales across all transactions
- Sales breakdown by category and region
- Top performing products
- Monthly sales trends
- High-value transaction analysis
- Comprehensive category and product performance metrics

See `sample_output.txt` for a complete example of the program output.

## Unit Tests

The test suite (`test_sales_analysis.py`) includes 15 test cases covering:

- ✅ Data loading from CSV
- ✅ Total sales calculation
- ✅ Category and region grouping
- ✅ Top products identification
- ✅ Average transaction calculation
- ✅ Monthly trend analysis
- ✅ High-value transaction filtering
- ✅ Category performance analysis
- ✅ Product revenue analysis
- ✅ Functional programming patterns (lambda usage)
- ✅ Stream operations (method chaining)
- ✅ Data aggregation verification
- ✅ Empty DataFrame handling
- ✅ Data type validation

Run tests with:
```bash
python test_sales_analysis.py
```

## Functional Programming Techniques Demonstrated

1. **Lambda Expressions**:
   - `lambda x: x.sum()` for aggregations
   - `lambda x: x >= threshold` for filtering
   - `lambda row: row['Amount'] * row['Quantity']` for row-wise calculations

2. **Map Operations**:
   - `.apply(lambda x: ...)` for element-wise transformations
   - `.map(lambda x: ...)` for series transformations

3. **Filter Operations**:
   - Boolean indexing: `df[df['Amount'].apply(lambda x: x > 100)]`

4. **Stream Operations**:
   - Method chaining: `df.groupby().sum().sort().head()`

5. **Aggregation**:
   - `.groupby().agg({'Amount': lambda x: x.sum()})`
   - Multiple lambdas: `{'Amount': [lambda x: x.sum(), lambda x: x.mean()]}`

## Expected Results

- All analyses execute successfully
- Results are accurate and properly formatted
- Functional programming patterns are clearly demonstrated
- All data aggregations are correct
- Console output shows all analysis results

## AI Usage

- I used Cursor to create this README file, as well as run the unit tests
- I used Cursor to beautify the presentation of my output
- I used Cursor to create the csv file
- I used Cursor to polish my comments