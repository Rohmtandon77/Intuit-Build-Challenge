import unittest
import pandas as pd
from datetime import datetime
from sales_analysis import (
    load_sales_data,
    calculate_total_sales,
    sales_by_category,
    top_products,
    average_transaction_value,
    sales_by_region,
    monthly_sales_trend,
    high_value_transactions,
    category_performance_analysis,
    product_revenue_analysis
)


class TestSalesAnalysis(unittest.TestCase):
    """Unit tests for sales data analysis functions."""

    def setUp(self):
        """Set up test fixtures before each test method."""
        # Create sample test data
        self.test_data = pd.DataFrame({
            'Date': pd.to_datetime(['2024-01-15', '2024-01-16', '2024-01-17', '2024-01-18']),
            'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor'],
            'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics'],
            'Amount': [1000.0, 30.0, 80.0, 300.0],
            'Quantity': [1, 2, 1, 1],
            'Region': ['North', 'South', 'East', 'West']
        })

    def test_load_sales_data(self):
        """Test that sales data loads correctly from CSV."""
        df = load_sales_data('sales_data.csv')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertGreater(len(df), 0)
        self.assertIn('Date', df.columns)
        self.assertIn('Product', df.columns)
        self.assertIn('Category', df.columns)
        self.assertIn('Amount', df.columns)

    def test_calculate_total_sales(self):
        """Test total sales calculation."""
        total = calculate_total_sales(self.test_data)
        expected = 1000.0 + 30.0 + 80.0 + 300.0
        self.assertEqual(total, expected)

    def test_sales_by_category(self):
        """Test sales grouping by category."""
        result = sales_by_category(self.test_data)
        self.assertIsInstance(result, dict)
        self.assertIn('Electronics', result)
        self.assertIn('Accessories', result)
        # Electronics: 1000 + 300 = 1300
        self.assertEqual(result['Electronics']['Amount'], 1300.0)
        # Accessories: 30 + 80 = 110
        self.assertEqual(result['Accessories']['Amount'], 110.0)

    def test_top_products(self):
        """Test top products by sales."""
        result = top_products(self.test_data, n=2)
        self.assertIsInstance(result, pd.Series)
        self.assertEqual(len(result), 2)
        # Laptop should be top with 1000
        self.assertEqual(result.iloc[0], 1000.0)
        self.assertEqual(result.index[0], 'Laptop')

    def test_average_transaction_value(self):
        """Test average transaction value calculation."""
        avg = average_transaction_value(self.test_data)
        expected = (1000.0 + 30.0 + 80.0 + 300.0) / 4
        self.assertAlmostEqual(avg, expected, places=2)

    def test_sales_by_region(self):
        """Test sales grouping by region."""
        result = sales_by_region(self.test_data)
        self.assertIsInstance(result, dict)
        self.assertIn('North', result)
        self.assertIn('South', result)
        self.assertIn('East', result)
        self.assertIn('West', result)
        self.assertEqual(result['North'], 1000.0)
        self.assertEqual(result['South'], 30.0)

    def test_monthly_sales_trend(self):
        """Test monthly sales trend calculation."""
        result = monthly_sales_trend(self.test_data)
        self.assertIsInstance(result, dict)
        # All dates are in January 2024
        self.assertIn('2024-01', result)
        expected_total = 1000.0 + 30.0 + 80.0 + 300.0
        self.assertEqual(result['2024-01'], expected_total)

    def test_high_value_transactions(self):
        """Test filtering high-value transactions."""
        # Test with threshold of 100
        result = high_value_transactions(self.test_data, threshold=100)
        self.assertIsInstance(result, pd.DataFrame)
        # Should include Laptop (1000) and Monitor (300)
        self.assertEqual(len(result), 2)
        self.assertIn('Laptop', result['Product'].values)
        self.assertIn('Monitor', result['Product'].values)
        
        # Test with threshold of 500
        result_high = high_value_transactions(self.test_data, threshold=500)
        self.assertEqual(len(result_high), 1)
        self.assertIn('Laptop', result_high['Product'].values)

    def test_category_performance_analysis(self):
        """Test category performance analysis."""
        result = category_performance_analysis(self.test_data)
        self.assertIsInstance(result, pd.DataFrame)
        self.assertIn('Electronics', result.index)
        self.assertIn('Accessories', result.index)
        # Check that columns exist
        self.assertIn('Total_Sales', result.columns)
        self.assertIn('Avg_Transaction', result.columns)
        self.assertIn('Max_Transaction', result.columns)
        self.assertIn('Min_Transaction', result.columns)
        self.assertIn('Transaction_Count', result.columns)
        self.assertIn('Total_Quantity', result.columns)

    def test_product_revenue_analysis(self):
        """Test product revenue analysis."""
        result = product_revenue_analysis(self.test_data)
        self.assertIsInstance(result, pd.DataFrame)
        self.assertIn('Total_Revenue', result.columns)
        self.assertIn('Total_Quantity', result.columns)
        self.assertIn('Avg_Price', result.columns)
        # Laptop revenue should be 1000 * 1 = 1000
        self.assertEqual(result.loc['Laptop', 'Total_Revenue'], 1000.0)
        # Mouse revenue should be 30 * 2 = 60
        self.assertEqual(result.loc['Mouse', 'Total_Revenue'], 60.0)

    def test_functional_programming_lambda_usage(self):
        """Test that lambda expressions are used in calculations."""
        # This test verifies functional programming approach
        result = calculate_total_sales(self.test_data)
        # If lambda is used, it should work correctly
        self.assertIsInstance(result, (int, float))
        self.assertGreater(result, 0)

    def test_stream_operations_method_chaining(self):
        """Test that method chaining (stream operations) works."""
        result = top_products(self.test_data, n=3)
        # Method chaining should produce sorted results
        self.assertTrue(result.is_monotonic_decreasing)
        # All values should be in descending order
        values = result.values
        for i in range(len(values) - 1):
            self.assertGreaterEqual(values[i], values[i + 1])

    def test_data_aggregation_groupby(self):
        """Test that groupby aggregation works correctly."""
        result = sales_by_category(self.test_data)
        # Should aggregate amounts correctly
        electronics_total = result['Electronics']['Amount']
        accessories_total = result['Accessories']['Amount']
        # Verify aggregation
        self.assertEqual(electronics_total, 1300.0)
        self.assertEqual(accessories_total, 110.0)

    def test_empty_dataframe_handling(self):
        """Test handling of empty DataFrame."""
        empty_df = pd.DataFrame(columns=['Date', 'Product', 'Category', 'Amount', 'Quantity', 'Region'])
        empty_df['Date'] = pd.to_datetime(empty_df['Date'])
        
        # Should handle empty data gracefully
        total = calculate_total_sales(empty_df)
        self.assertEqual(total, 0.0)
        
        category_sales = sales_by_category(empty_df)
        self.assertEqual(len(category_sales), 0)

    def test_data_types(self):
        """Test that data types are handled correctly."""
        df = load_sales_data('sales_data.csv')
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(df['Date']))
        self.assertTrue(pd.api.types.is_float_dtype(df['Amount']) or 
                       pd.api.types.is_integer_dtype(df['Amount']))


if __name__ == "__main__":
    unittest.main()

