import unittest
from sales_analysis import SalesAnalyzer, SalesRecord

class TestSalesAnalyzer(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.csv_file_path = '/Users/creliohealth/Documents/build-challenge-intuit/assignment 2/sales.csv'
        cls.analyzer = SalesAnalyzer(cls.csv_file_path)
    
    def test_data_loading(self) -> None:
        self.assertGreater(len(self.analyzer.sales_data), 0)
        self.assertIsInstance(self.analyzer.sales_data[0], SalesRecord)
        self.assertEqual(len(self.analyzer.sales_data), 2823)
    
    def test_functional_programming_total_revenue(self) -> None:
        total_revenue = self.analyzer.total_revenue()
        self.assertIsInstance(total_revenue, float)
        self.assertGreater(total_revenue, 0)
        manual_total = sum(record.sales for record in self.analyzer.sales_data)
        self.assertAlmostEqual(total_revenue, manual_total, places=2)
    
    def test_stream_operations_filter_by_country(self) -> None:
        usa_sales = self.analyzer.filter_by_country('USA')
        self.assertIsInstance(usa_sales, list)
        for record in usa_sales:
            self.assertEqual(record.country, 'USA')
        self.assertGreater(len(usa_sales), 0)
    
    def test_stream_operations_filter_by_territory(self) -> None:
        emea_sales = self.analyzer.filter_by_territory('EMEA')
        self.assertIsInstance(emea_sales, list)
        for record in emea_sales:
            self.assertEqual(record.territory, 'EMEA')
        self.assertGreater(len(emea_sales), 0)
    
    def test_stream_operations_filter_by_product_line(self) -> None:
        classic_cars = self.analyzer.filter_by_product_line('Classic Cars')
        self.assertIsInstance(classic_cars, list)
        for record in classic_cars:
            self.assertEqual(record.product_line, 'Classic Cars')
        self.assertGreater(len(classic_cars), 0)
    
    def test_stream_operations_filter_by_status(self) -> None:
        shipped_orders = self.analyzer.filter_by_status('Shipped')
        self.assertIsInstance(shipped_orders, list)
        for record in shipped_orders:
            self.assertEqual(record.status, 'Shipped')
        self.assertGreater(len(shipped_orders), 0)
    
    def test_data_aggregation_revenue_by_country(self) -> None:
        revenue_by_country = self.analyzer.revenue_by_country()
        self.assertIsInstance(revenue_by_country, dict)
        self.assertIn('USA', revenue_by_country)
        self.assertGreater(revenue_by_country['USA'], 0)
    
    def test_data_aggregation_revenue_by_territory(self) -> None:
        revenue_by_territory = self.analyzer.revenue_by_territory()
        self.assertIsInstance(revenue_by_territory, dict)
        self.assertGreater(len(revenue_by_territory), 0)
        for territory, revenue in revenue_by_territory.items():
            self.assertGreater(revenue, 0)
    
    def test_data_aggregation_revenue_by_product_line(self) -> None:
        revenue_by_product = self.analyzer.revenue_by_product_line()
        self.assertIsInstance(revenue_by_product, dict)
        self.assertGreater(len(revenue_by_product), 0)
        for product, revenue in revenue_by_product.items():
            self.assertGreater(revenue, 0)
    
    def test_data_aggregation_revenue_by_year(self) -> None:
        revenue_by_year = self.analyzer.revenue_by_year()
        self.assertIsInstance(revenue_by_year, dict)
        self.assertGreater(len(revenue_by_year), 0)
    
    def test_data_aggregation_revenue_by_quarter(self) -> None:
        revenue_by_quarter = self.analyzer.revenue_by_quarter()
        self.assertIsInstance(revenue_by_quarter, dict)
        self.assertGreater(len(revenue_by_quarter), 0)
    
    def test_data_aggregation_revenue_by_deal_size(self) -> None:
        revenue_by_deal_size = self.analyzer.revenue_by_deal_size()
        self.assertIsInstance(revenue_by_deal_size, dict)
        self.assertIn('Large', revenue_by_deal_size)
        self.assertIn('Medium', revenue_by_deal_size)
        self.assertIn('Small', revenue_by_deal_size)
    
    def test_data_aggregation_quantity_by_product_line(self) -> None:
        quantity_by_product = self.analyzer.quantity_by_product_line()
        self.assertIsInstance(quantity_by_product, dict)
        total_quantity = sum(quantity_by_product.values())
        self.assertGreater(total_quantity, 0)
    
    def test_lambda_expressions_filter_min_quantity(self) -> None:
        filtered_sales = self.analyzer.filter_by_min_quantity(45)
        self.assertIsInstance(filtered_sales, list)
        for record in filtered_sales:
            self.assertGreaterEqual(record.quantity_ordered, 45)
    
    def test_lambda_expressions_filter_min_value(self) -> None:
        high_value_sales = self.analyzer.get_sales_above_value(10000)
        self.assertIsInstance(high_value_sales, list)
        for record in high_value_sales:
            self.assertGreaterEqual(record.sales, 10000)
    
    def test_lambda_expressions_transform(self) -> None:
        summary = self.analyzer.transform_to_summary()
        self.assertIsInstance(summary, list)
        self.assertEqual(len(summary), len(self.analyzer.sales_data))
        self.assertIsInstance(summary[0], dict)
        self.assertIn('order_number', summary[0])
        self.assertIn('product_line', summary[0])
        self.assertIn('sales', summary[0])
    
    def test_average_price_calculation(self) -> None:
        avg_prices = self.analyzer.average_price_by_product_line()
        self.assertIsInstance(avg_prices, dict)
        for product, price in avg_prices.items():
            self.assertGreater(price, 0)
    
    def test_average_order_value(self) -> None:
        avg_order_value = self.analyzer.average_order_value()
        self.assertIsInstance(avg_order_value, float)
        self.assertGreater(avg_order_value, 0)
    
    def test_top_customers_by_revenue(self) -> None:
        top_customers = self.analyzer.top_customers_by_revenue(10)
        self.assertIsInstance(top_customers, list)
        self.assertEqual(len(top_customers), 10)
        self.assertIsInstance(top_customers[0], tuple)
        self.assertIsInstance(top_customers[0][0], str)
        self.assertIsInstance(top_customers[0][1], float)
    
    def test_top_product_lines_by_revenue(self) -> None:
        top_products = self.analyzer.top_product_lines_by_revenue(5)
        self.assertIsInstance(top_products, list)
        self.assertLessEqual(len(top_products), 5)
    
    def test_count_orders_by_status(self) -> None:
        status_count = self.analyzer.count_orders_by_status()
        self.assertIsInstance(status_count, dict)
        total_count = sum(status_count.values())
        self.assertEqual(total_count, len(self.analyzer.sales_data))
    
    def test_count_orders_by_territory(self) -> None:
        territory_count = self.analyzer.count_orders_by_territory()
        self.assertIsInstance(territory_count, dict)
        total_count = sum(territory_count.values())
        self.assertEqual(total_count, len(self.analyzer.sales_data))
    
    def test_filter_by_year(self) -> None:
        year_2003_orders = self.analyzer.filter_by_year(2003)
        self.assertIsInstance(year_2003_orders, list)
        for record in year_2003_orders:
            self.assertEqual(record.year_id, 2003)
    
    def test_filter_by_deal_size(self) -> None:
        large_deals = self.analyzer.filter_by_deal_size('Large')
        self.assertIsInstance(large_deals, list)
        for record in large_deals:
            self.assertEqual(record.deal_size, 'Large')
    
    def test_shipped_orders(self) -> None:
        shipped = self.analyzer.get_shipped_orders()
        self.assertIsInstance(shipped, list)
        for record in shipped:
            self.assertEqual(record.status, 'Shipped')
    
    def test_disputed_orders(self) -> None:
        disputed = self.analyzer.get_disputed_orders()
        self.assertIsInstance(disputed, list)
        for record in disputed:
            self.assertEqual(record.status, 'Disputed')
    
    def test_large_deals(self) -> None:
        large_deals = self.analyzer.get_large_deals()
        self.assertIsInstance(large_deals, list)
        for record in large_deals:
            self.assertEqual(record.deal_size, 'Large')
    
    def test_empty_filter_results(self) -> None:
        non_existent_sales = self.analyzer.filter_by_country('NonExistentCountry')
        self.assertEqual(len(non_existent_sales), 0)
    
    def test_reduce_operation(self) -> None:
        total_revenue = self.analyzer.total_revenue()
        manual_sum = sum(record.sales for record in self.analyzer.sales_data)
        self.assertAlmostEqual(total_revenue, manual_sum, places=2)
    
    def test_all_records_have_required_fields(self) -> None:
        for record in self.analyzer.sales_data[:10]:
            self.assertIsNotNone(record.order_number)
            self.assertIsNotNone(record.product_line)
            self.assertIsNotNone(record.country)
            self.assertIsNotNone(record.territory)
            self.assertIsNotNone(record.deal_size)
    
    def test_sales_field_exists(self) -> None:
        for record in self.analyzer.sales_data[:10]:
            self.assertIsNotNone(record.sales)
            self.assertGreater(record.sales, 0)
    
    def test_revenue_aggregation_consistency(self) -> None:
        revenue_by_country = self.analyzer.revenue_by_country()
        total_from_countries = sum(revenue_by_country.values())
        self.assertAlmostEqual(total_from_countries, self.analyzer.total_revenue(), places=2)
    
    def test_filter_chain_operations(self) -> None:
        usa_classic_cars = [
            record for record in self.analyzer.filter_by_country('USA')
            if record.product_line == 'Classic Cars'
        ]
        self.assertIsInstance(usa_classic_cars, list)
        for record in usa_classic_cars:
            self.assertEqual(record.country, 'USA')
            self.assertEqual(record.product_line, 'Classic Cars')
    
    def test_multiple_year_data(self) -> None:
        revenue_by_year = self.analyzer.revenue_by_year()
        self.assertGreater(len(revenue_by_year), 1)
    
    def test_territory_coverage(self) -> None:
        territories = set(record.territory for record in self.analyzer.sales_data)
        self.assertGreater(len(territories), 1)
    
    def test_product_line_diversity(self) -> None:
        product_lines = set(record.product_line for record in self.analyzer.sales_data)
        self.assertGreater(len(product_lines), 3)

if __name__ == "__main__":
    unittest.main()
