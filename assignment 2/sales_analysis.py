import csv
from typing import List, Dict, Any
from functools import reduce
from collections import defaultdict
from datetime import datetime

class SalesRecord:
    def __init__(self, order_number: str, quantity_ordered: int, price_each: float, order_line_number: int, sales: float, order_date: str, status: str, qtr_id: int, month_id: int, year_id: int, product_line: str, msrp: float, product_code: str, customer_name: str, phone: str, address_line1: str, address_line2: str, city: str, state: str, postal_code: str, country: str, territory: str, contact_lastname: str, contact_firstname: str, deal_size: str):
        self.order_number = order_number
        self.quantity_ordered = quantity_ordered
        self.price_each = price_each
        self.order_line_number = order_line_number
        self.sales = sales
        self.order_date = order_date
        self.status = status
        self.qtr_id = qtr_id
        self.month_id = month_id
        self.year_id = year_id
        self.product_line = product_line
        self.msrp = msrp
        self.product_code = product_code
        self.customer_name = customer_name
        self.phone = phone
        self.address_line1 = address_line1
        self.address_line2 = address_line2
        self.city = city
        self.state = state
        self.postal_code = postal_code
        self.country = country
        self.territory = territory
        self.contact_lastname = contact_lastname
        self.contact_firstname = contact_firstname
        self.deal_size = deal_size
    
    def __repr__(self) -> str:
        return f"SalesRecord(order={self.order_number}, product_line={self.product_line}, sales=${self.sales:.2f}, customer={self.customer_name}, country={self.country})"

class SalesAnalyzer:
    def __init__(self, csv_file_path: str):
        self.csv_file_path = csv_file_path
        self.sales_data: List[SalesRecord] = []
        self._load_data()
    
    def _load_data(self) -> None:
        with open(self.csv_file_path, 'r', encoding='utf-8', errors='ignore') as file:
            csv_reader = csv.DictReader(file)
            self.sales_data = [
                SalesRecord(
                    order_number=row['ORDERNUMBER'],
                    quantity_ordered=int(row['QUANTITYORDERED']),
                    price_each=float(row['PRICEEACH']),
                    order_line_number=int(row['ORDERLINENUMBER']),
                    sales=float(row['SALES']),
                    order_date=row['ORDERDATE'],
                    status=row['STATUS'],
                    qtr_id=int(row['QTR_ID']),
                    month_id=int(row['MONTH_ID']),
                    year_id=int(row['YEAR_ID']),
                    product_line=row['PRODUCTLINE'],
                    msrp=float(row['MSRP']),
                    product_code=row['PRODUCTCODE'],
                    customer_name=row['CUSTOMERNAME'],
                    phone=row['PHONE'],
                    address_line1=row['ADDRESSLINE1'],
                    address_line2=row['ADDRESSLINE2'],
                    city=row['CITY'],
                    state=row['STATE'],
                    postal_code=row['POSTALCODE'],
                    country=row['COUNTRY'],
                    territory=row['TERRITORY'],
                    contact_lastname=row['CONTACTLASTNAME'],
                    contact_firstname=row['CONTACTFIRSTNAME'],
                    deal_size=row['DEALSIZE']
                )
                for row in csv_reader
            ]
    
    def total_revenue(self) -> float:
        return reduce(lambda acc, record: acc + record.sales, self.sales_data, 0.0)
    
    def revenue_by_country(self) -> Dict[str, float]:
        country_revenue: Dict[str, float] = defaultdict(float)
        for record in self.sales_data:
            country_revenue[record.country] += record.sales
        return dict(sorted(country_revenue.items(), key=lambda x: x[1], reverse=True))
    
    def revenue_by_territory(self) -> Dict[str, float]:
        territory_revenue: Dict[str, float] = defaultdict(float)
        for record in self.sales_data:
            territory_revenue[record.territory] += record.sales
        return dict(sorted(territory_revenue.items(), key=lambda x: x[1], reverse=True))
    
    def revenue_by_product_line(self) -> Dict[str, float]:
        product_revenue: Dict[str, float] = defaultdict(float)
        for record in self.sales_data:
            product_revenue[record.product_line] += record.sales
        return dict(sorted(product_revenue.items(), key=lambda x: x[1], reverse=True))
    
    def revenue_by_year(self) -> Dict[int, float]:
        year_revenue: Dict[int, float] = defaultdict(float)
        for record in self.sales_data:
            year_revenue[record.year_id] += record.sales
        return dict(sorted(year_revenue.items()))
    
    def revenue_by_quarter(self) -> Dict[str, float]:
        quarter_revenue: Dict[str, float] = defaultdict(float)
        for record in self.sales_data:
            quarter_key = f"{record.year_id}-Q{record.qtr_id}"
            quarter_revenue[quarter_key] += record.sales
        return dict(sorted(quarter_revenue.items()))
    
    def revenue_by_deal_size(self) -> Dict[str, float]:
        deal_revenue: Dict[str, float] = defaultdict(float)
        for record in self.sales_data:
            deal_revenue[record.deal_size] += record.sales
        return dict(sorted(deal_revenue.items(), key=lambda x: x[1], reverse=True))
    
    def quantity_by_product_line(self) -> Dict[str, int]:
        product_quantity: Dict[str, int] = defaultdict(int)
        for record in self.sales_data:
            product_quantity[record.product_line] += record.quantity_ordered
        return dict(sorted(product_quantity.items(), key=lambda x: x[1], reverse=True))
    
    def average_order_value(self) -> float:
        unique_orders = len(set(record.order_number for record in self.sales_data))
        return self.total_revenue() / unique_orders if unique_orders > 0 else 0.0
    
    def average_price_by_product_line(self) -> Dict[str, float]:
        product_prices: Dict[str, List[float]] = defaultdict(list)
        for record in self.sales_data:
            product_prices[record.product_line].append(record.price_each)
        return {
            product: sum(prices) / len(prices)
            for product, prices in sorted(product_prices.items())
        }
    
    def top_customers_by_revenue(self, limit: int = 10) -> List[tuple[str, float]]:
        customer_revenue: Dict[str, float] = defaultdict(float)
        for record in self.sales_data:
            customer_revenue[record.customer_name] += record.sales
        return sorted(customer_revenue.items(), key=lambda x: x[1], reverse=True)[:limit]
    
    def top_product_lines_by_revenue(self, limit: int = 5) -> List[tuple[str, float]]:
        return list(self.revenue_by_product_line().items())[:limit]
    
    def filter_by_country(self, country: str) -> List[SalesRecord]:
        return list(filter(lambda record: record.country == country, self.sales_data))
    
    def filter_by_territory(self, territory: str) -> List[SalesRecord]:
        return list(filter(lambda record: record.territory == territory, self.sales_data))
    
    def filter_by_product_line(self, product_line: str) -> List[SalesRecord]:
        return list(filter(lambda record: record.product_line == product_line, self.sales_data))
    
    def filter_by_status(self, status: str) -> List[SalesRecord]:
        return list(filter(lambda record: record.status == status, self.sales_data))
    
    def filter_by_year(self, year: int) -> List[SalesRecord]:
        return list(filter(lambda record: record.year_id == year, self.sales_data))
    
    def filter_by_deal_size(self, deal_size: str) -> List[SalesRecord]:
        return list(filter(lambda record: record.deal_size == deal_size, self.sales_data))
    
    def filter_by_min_quantity(self, min_quantity: int) -> List[SalesRecord]:
        return list(filter(lambda record: record.quantity_ordered >= min_quantity, self.sales_data))
    
    def get_sales_above_value(self, min_value: float) -> List[SalesRecord]:
        return list(filter(lambda record: record.sales >= min_value, self.sales_data))
    
    def transform_to_summary(self) -> List[Dict[str, Any]]:
        return list(map(
            lambda record: {
                'order_number': record.order_number,
                'product_line': record.product_line,
                'sales': record.sales,
                'country': record.country,
                'territory': record.territory,
                'deal_size': record.deal_size
            },
            self.sales_data
        ))
    
    def count_orders_by_status(self) -> Dict[str, int]:
        status_count: Dict[str, int] = defaultdict(int)
        for record in self.sales_data:
            status_count[record.status] += 1
        return dict(sorted(status_count.items(), key=lambda x: x[1], reverse=True))
    
    def count_orders_by_territory(self) -> Dict[str, int]:
        territory_count: Dict[str, int] = defaultdict(int)
        for record in self.sales_data:
            territory_count[record.territory] += 1
        return dict(sorted(territory_count.items(), key=lambda x: x[1], reverse=True))
    
    def get_shipped_orders(self) -> List[SalesRecord]:
        return self.filter_by_status('Shipped')
    
    def get_disputed_orders(self) -> List[SalesRecord]:
        return self.filter_by_status('Disputed')
    
    def get_large_deals(self) -> List[SalesRecord]:
        return self.filter_by_deal_size('Large')

def main() -> None:
    print("=" * 80)
    print("COMPREHENSIVE SALES DATA ANALYSIS REPORT")
    print("Data Source: Kaggle Sample Sales Data")
    print("=" * 80)
    analyzer = SalesAnalyzer('/Users/creliohealth/Documents/build-challenge-intuit/assignment 2/sales.csv')
    print(f"\n📊 OVERALL METRICS")
    print(f"{'─' * 80}")
    print(f"Total Revenue: ${analyzer.total_revenue():,.2f}")
    print(f"Total Order Lines: {len(analyzer.sales_data):,}")
    unique_orders = len(set(record.order_number for record in analyzer.sales_data))
    print(f"Unique Orders: {unique_orders:,}")
    print(f"Average Order Value: ${analyzer.average_order_value():,.2f}")
    print(f"\n🌍 TOP 10 COUNTRIES BY REVENUE")
    print(f"{'─' * 80}")
    for i, (country, revenue) in enumerate(list(analyzer.revenue_by_country().items())[:10], 1):
        print(f"   {i:2}. {country:20} ${revenue:>12,.2f}")
    print(f"\n🗺️  REVENUE BY TERRITORY")
    print(f"{'─' * 80}")
    for territory, revenue in analyzer.revenue_by_territory().items():
        print(f"   {territory:15} ${revenue:>12,.2f}")
    print(f"\n📦 REVENUE BY PRODUCT LINE")
    print(f"{'─' * 80}")
    for product_line, revenue in analyzer.revenue_by_product_line().items():
        print(f"   {product_line:25} ${revenue:>12,.2f}")
    print(f"\n📅 REVENUE BY YEAR")
    print(f"{'─' * 80}")
    for year, revenue in analyzer.revenue_by_year().items():
        print(f"   {year:10} ${revenue:>12,.2f}")
    print(f"\n📈 REVENUE BY QUARTER (Last 8 Quarters)")
    print(f"{'─' * 80}")
    for quarter, revenue in list(analyzer.revenue_by_quarter().items())[-8:]:
        print(f"   {quarter:15} ${revenue:>12,.2f}")
    print(f"\n💰 REVENUE BY DEAL SIZE")
    print(f"{'─' * 80}")
    for deal_size, revenue in analyzer.revenue_by_deal_size().items():
        print(f"   {deal_size:15} ${revenue:>12,.2f}")
    print(f"\n🏆 TOP 10 CUSTOMERS BY REVENUE")
    print(f"{'─' * 80}")
    for i, (customer, revenue) in enumerate(analyzer.top_customers_by_revenue(10), 1):
        print(f"   {i:2}. {customer:40} ${revenue:>10,.2f}")
    print(f"\n📊 QUANTITY SOLD BY PRODUCT LINE")
    print(f"{'─' * 80}")
    for product_line, quantity in analyzer.quantity_by_product_line().items():
        print(f"   {product_line:25} {quantity:>8,} units")
    print(f"\n💵 AVERAGE PRICE BY PRODUCT LINE")
    print(f"{'─' * 80}")
    for product_line, avg_price in analyzer.average_price_by_product_line().items():
        print(f"   {product_line:25} ${avg_price:>8,.2f}")
    print(f"\n📋 ORDER STATUS DISTRIBUTION")
    print(f"{'─' * 80}")
    for status, count in analyzer.count_orders_by_status().items():
        print(f"   {status:15} {count:>8,} orders")
    print(f"\n🗺️  ORDER COUNT BY TERRITORY")
    print(f"{'─' * 80}")
    for territory, count in analyzer.count_orders_by_territory().items():
        print(f"   {territory:15} {count:>8,} orders")
    print(f"\n🔍 HIGH VOLUME ORDERS (Quantity >= 45)")
    print(f"{'─' * 80}")
    high_quantity_orders = analyzer.filter_by_min_quantity(45)[:10]
    for record in high_quantity_orders:
        print(f"   Order {record.order_number}: {record.product_line:20} Qty: {record.quantity_ordered:>3} | ${record.sales:>10,.2f}")
    print(f"\n💎 HIGH VALUE ORDERS (Sales >= $10,000)")
    print(f"{'─' * 80}")
    high_value_orders = analyzer.get_sales_above_value(10000)[:10]
    for record in high_value_orders:
        print(f"   Order {record.order_number}: {record.product_line:20} {record.customer_name:30} | ${record.sales:>10,.2f}")
    print(f"\n🚢 SHIPPED ORDERS ANALYSIS")
    print(f"{'─' * 80}")
    shipped = analyzer.get_shipped_orders()
    shipped_revenue = sum(record.sales for record in shipped)
    print(f"   Total Shipped Orders: {len(shipped):,}")
    print(f"   Shipped Revenue: ${shipped_revenue:,.2f}")
    print(f"   Percentage of Total: {(shipped_revenue / analyzer.total_revenue() * 100):.2f}%")
    print(f"\n⚠️  DISPUTED ORDERS ANALYSIS")
    print(f"{'─' * 80}")
    disputed = analyzer.get_disputed_orders()
    disputed_revenue = sum(record.sales for record in disputed)
    print(f"   Total Disputed Orders: {len(disputed):,}")
    print(f"   Disputed Revenue: ${disputed_revenue:,.2f}")
    if disputed:
        print(f"   Percentage of Total: {(disputed_revenue / analyzer.total_revenue() * 100):.2f}%")
    print(f"\n🎯 LARGE DEALS ANALYSIS")
    print(f"{'─' * 80}")
    large_deals = analyzer.get_large_deals()
    large_deals_revenue = sum(record.sales for record in large_deals)
    print(f"   Total Large Deals: {len(large_deals):,}")
    print(f"   Large Deals Revenue: ${large_deals_revenue:,.2f}")
    print(f"   Percentage of Total: {(large_deals_revenue / analyzer.total_revenue() * 100):.2f}%")
    print(f"\n🌎 USA MARKET ANALYSIS")
    print(f"{'─' * 80}")
    usa_orders = analyzer.filter_by_country('USA')
    usa_revenue = sum(record.sales for record in usa_orders)
    print(f"   Total USA Orders: {len(usa_orders):,}")
    print(f"   USA Revenue: ${usa_revenue:,.2f}")
    print(f"   Percentage of Total: {(usa_revenue / analyzer.total_revenue() * 100):.2f}%")
    print(f"\n🚗 CLASSIC CARS ANALYSIS")
    print(f"{'─' * 80}")
    classic_cars = analyzer.filter_by_product_line('Classic Cars')
    classic_cars_revenue = sum(record.sales for record in classic_cars)
    print(f"   Total Classic Cars Orders: {len(classic_cars):,}")
    print(f"   Classic Cars Revenue: ${classic_cars_revenue:,.2f}")
    print(f"   Percentage of Total: {(classic_cars_revenue / analyzer.total_revenue() * 100):.2f}%")
    print("\n" + "=" * 80)
    print("Analysis demonstrates functional programming with:")
    print("- Lambda expressions for filtering and transforming")
    print("- Reduce operations for aggregation")
    print("- Map operations for data transformation")
    print("- Stream operations for data processing")
    print("=" * 80)

if __name__ == "__main__":
    main()
