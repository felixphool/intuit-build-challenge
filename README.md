# Build Challenge - Intuit

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Project Structure](#project-structure)
4. [Setup Instructions](#setup-instructions)
5. [Assignment 1: Producer-Consumer Pattern](#assignment-1-producer-consumer-pattern)
   - [Description](#assignment-1-description)
   - [Implementation Details](#assignment-1-implementation-details)
   - [How to Run](#how-to-run-assignment-1)
   - [Sample Output](#sample-output-assignment-1)
   - [Unit Tests](#unit-tests-assignment-1)
6. [Assignment 2: Sales Data Analysis](#assignment-2-sales-data-analysis)
   - [Description](#assignment-2-description)
   - [Dataset Information](#dataset-information)
   - [Implementation Details](#assignment-2-implementation-details)
   - [How to Run](#how-to-run-assignment-2)
   - [Sample Output](#sample-output-assignment-2)
   - [Unit Tests](#unit-tests-assignment-2)
7. [Testing](#testing)
8. [Verification Checklist](#verification-checklist)

---

## Overview

This repository contains solutions for two programming challenges:

**Assignment 1:** Implements a classic producer-consumer pattern demonstrating thread synchronization, concurrent programming, blocking queues, and wait/notify mechanisms.

**Assignment 2:** Performs comprehensive data analysis on a real-world sales dataset using functional programming paradigms including lambda expressions, stream operations (map, filter, reduce), and data aggregation.

---

## Prerequisites

- **Python:** Version 3.8 or higher
- **Operating System:** macOS, Linux, or Windows
- **Dependencies:** None (uses only Python standard library)

---

## Project Structure

```
build-challenge-intuit/
├── README.md                          # This file
├── requirements.txt                   # Dependency file (standard library only)
├── run_all_tests.sh                   # Script to run all tests
├── assignment 1/
│   ├── producer_consumer.py           # Main implementation
│   └── test_producer_consumer.py      # Unit tests (8 tests)
└── assignment 2/
    ├── sales.csv                      # Sales dataset (2,823 records)
    ├── sales_analysis.py              # Main implementation
    └── test_sales_analysis.py         # Unit tests (36 tests)
```

---

## Setup Instructions

### Step 1: Clone or Download Repository

```bash
git clone <your-repository-url>
cd build-challenge-intuit
```

### Step 2: Verify Python Version

```bash
python3 --version
```

Ensure version is 3.8 or higher.

### Step 3: Update File Paths (Important)

Both assignment files contain absolute paths that need to be updated to match your local system.

#### For Assignment 2:

Open `assignment 2/sales_analysis.py` and update line 237:

```python
# Change this line:
analyzer = SalesAnalyzer('/Users/creliohealth/Documents/build-challenge-intuit/assignment 2/sales.csv')

# To your actual path:
analyzer = SalesAnalyzer('/YOUR/PATH/TO/build-challenge-intuit/assignment 2/sales.csv')
```

Open `assignment 2/test_sales_analysis.py` and update line 7:

```python
# Change this line:
cls.csv_file_path = '/Users/creliohealth/Documents/build-challenge-intuit/assignment 2/sales.csv'

# To your actual path:
cls.csv_file_path = '/YOUR/PATH/TO/build-challenge-intuit/assignment 2/sales.csv'
```

**Alternative:** Use relative paths by replacing with:
```python
import os
csv_path = os.path.join(os.path.dirname(__file__), 'sales.csv')
```

### Step 4: Verify Installation

```bash
# Quick verification
python3 -c "import threading, queue, csv, functools, collections; print('All modules available')"
```

---

## Assignment 1: Producer-Consumer Pattern

### Assignment 1 Description

Implements a classic producer-consumer pattern demonstrating thread synchronization and communication. The program simulates concurrent data transfer between:
- A **producer thread** that reads items from a source container and places them into a shared queue
- A **consumer thread** that reads items from the queue and stores them in a destination container

### Assignment 1 Implementation Details

**Key Components:**

1. **ProducerConsumer Class:**
   - Manages shared queue with configurable buffer size
   - Maintains source and destination containers
   - Implements thread-safe operations

2. **Producer Method:**
   - Iterates through source container
   - Places items into shared queue
   - Signals completion via threading event

3. **Consumer Method:**
   - Retrieves items from shared queue
   - Stores items in destination container
   - Continues until producer finishes and queue is empty

4. **Synchronization Mechanisms:**
   - `queue.Queue`: Thread-safe blocking queue
   - `threading.Lock`: Protects shared destination container
   - `threading.Event`: Signals producer completion

### How to Run Assignment 1

```bash
cd "assignment 1"
python3 producer_consumer.py
```

### Sample Output Assignment 1

```
Starting Producer-Consumer Pattern Demonstration

Producer: Produced item 1. Queue size: 1
Consumer: Consumed item 1. Destination size: 1
Producer: Produced item 2. Queue size: 1
Consumer: Consumed item 2. Destination size: 2
Producer: Produced item 3. Queue size: 1
Producer: Produced item 4. Queue size: 2
Consumer: Consumed item 3. Destination size: 3
Producer: Produced item 5. Queue size: 2
Consumer: Consumed item 4. Destination size: 4
Producer: Produced item 6. Queue size: 2
Producer: Produced item 7. Queue size: 3
Consumer: Consumed item 5. Destination size: 5
Producer: Produced item 8. Queue size: 3
Consumer: Consumed item 6. Destination size: 6
Producer: Produced item 9. Queue size: 3
Consumer: Consumed item 7. Destination size: 7
Producer: Produced item 10. Queue size: 3
Consumer: Consumed item 8. Destination size: 8
Producer: Produced item 11. Queue size: 3
Consumer: Consumed item 9. Destination size: 9
Producer: Produced item 12. Queue size: 3
Consumer: Consumed item 10. Destination size: 10
Producer: Produced item 13. Queue size: 3
Consumer: Consumed item 11. Destination size: 11
Producer: Produced item 14. Queue size: 3
Consumer: Consumed item 12. Destination size: 12
Producer: Produced item 15. Queue size: 3
Consumer: Consumed item 13. Destination size: 13
Producer: Produced item 16. Queue size: 3
Consumer: Consumed item 14. Destination size: 14
Producer: Produced item 17. Queue size: 3
Consumer: Consumed item 15. Destination size: 15
Producer: Produced item 18. Queue size: 3
Consumer: Consumed item 16. Destination size: 16
Producer: Produced item 19. Queue size: 3
Consumer: Consumed item 17. Destination size: 17
Producer: Produced item 20. Queue size: 3
Consumer: Consumed item 18. Destination size: 18
Producer: Finished producing all items.
Consumer: Consumed item 19. Destination size: 19
Consumer: Consumed item 20. Destination size: 20
Consumer: Finished consuming all items.

Final Results:
Source Container: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
Destination Container: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
All items transferred successfully: True
```

### Unit Tests Assignment 1

**Test File:** `test_producer_consumer.py`

**Total Tests:** 8

**Test Coverage:**

1. **test_thread_synchronization**
   - Verifies complete producer-consumer workflow
   - Ensures all items transferred correctly
   - Validates data integrity

2. **test_concurrent_programming**
   - Confirms threads execute concurrently
   - Verifies thread identifiers are unique
   - Checks proper thread lifecycle

3. **test_blocking_queue**
   - Tests queue capacity limits
   - Verifies blocking behavior when full
   - Validates queue operations

4. **test_wait_notify_mechanism**
   - Tests threading.Event for signaling
   - Verifies set/clear operations
   - Ensures proper thread coordination

5. **test_queue_operations**
   - Tests put and get operations
   - Verifies queue size tracking
   - Validates FIFO ordering

6. **test_lock_mechanism**
   - Tests thread-safe access to shared resources
   - Verifies lock acquisition and release
   - Ensures no race conditions

7. **test_data_integrity**
   - Confirms all items transferred
   - Verifies no data loss or duplication
   - Validates final state

8. **test_empty_queue_timeout**
   - Tests timeout behavior on empty queue
   - Verifies proper exception handling
   - Ensures non-blocking behavior with timeout

**Running Tests:**

```bash
cd "assignment 1"
python3 -m unittest test_producer_consumer.py -v
```

**Expected Output:**

```
test_blocking_queue ... ok
test_concurrent_programming ... ok
test_data_integrity ... ok
test_empty_queue_timeout ... ok
test_lock_mechanism ... ok
test_queue_operations ... ok
test_thread_synchronization ... ok
test_wait_notify_mechanism ... ok

----------------------------------------------------------------------
Ran 8 tests in 14.369s

OK
```

---

## Assignment 2: Sales Data Analysis

### Assignment 2 Description

Develops an application demonstrating proficiency with functional programming paradigms by performing various aggregation and grouping operations on sales data. The program reads a CSV file containing real-world sales transactions and executes multiple analytical queries using functional programming techniques including lambda expressions, map, filter, and reduce operations.

### Dataset Information

**Data Source:** Kaggle Sample Sales Data (Open Source)

**Dataset Link:** https://www.kaggle.com/datasets/kyanyoga/sample-sales-data/data

**Dataset Specifications:**
- Total Records: 2,823 sales transactions
- Time Period: 2003-2005 (3 years)
- Geographic Coverage: 19 countries across 4 territories
- Product Lines: 7 distinct categories
- Total Revenue: $10,032,628.85

**Dataset Fields (25 total):**

| Category | Fields |
|----------|--------|
| Order Information | ORDERNUMBER, QUANTITYORDERED, PRICEEACH, ORDERLINENUMBER, SALES |
| Temporal Data | ORDERDATE, QTR_ID, MONTH_ID, YEAR_ID |
| Product Details | PRODUCTLINE, PRODUCTCODE, MSRP |
| Customer Information | CUSTOMERNAME, PHONE, CONTACTLASTNAME, CONTACTFIRSTNAME |
| Geographic Data | ADDRESSLINE1, ADDRESSLINE2, CITY, STATE, POSTALCODE, COUNTRY, TERRITORY |
| Business Metrics | STATUS, DEALSIZE |

**Territories:**
- EMEA (Europe, Middle East, Africa)
- NA (North America)
- APAC (Asia-Pacific)
- Japan

**Product Lines:**
- Classic Cars
- Vintage Cars
- Motorcycles
- Trucks and Buses
- Planes
- Ships
- Trains

**Deal Sizes:**
- Small
- Medium
- Large

### Assignment 2 Implementation Details

**Key Components:**

1. **SalesRecord Class:**
   - Encapsulates all 25 fields from CSV
   - Provides structured access to sales data
   - Maintains data integrity

2. **SalesAnalyzer Class:**
   - Loads and parses CSV data
   - Implements functional programming operations
   - Provides comprehensive analysis methods

3. **Analysis Methods (Using Functional Programming):**

   **Revenue Aggregation (using reduce):**
   - `total_revenue()` - Aggregates total sales using reduce
   - `revenue_by_country()` - Groups revenue by country
   - `revenue_by_territory()` - Groups revenue by territory
   - `revenue_by_product_line()` - Groups revenue by product
   - `revenue_by_year()` - Temporal revenue analysis
   - `revenue_by_quarter()` - Quarterly revenue trends
   - `revenue_by_deal_size()` - Revenue by deal classification

   **Filtering Operations (using filter and lambda):**
   - `filter_by_country()` - Filters records by country
   - `filter_by_territory()` - Filters records by territory
   - `filter_by_product_line()` - Filters records by product
   - `filter_by_status()` - Filters records by order status
   - `filter_by_year()` - Filters records by year
   - `filter_by_deal_size()` - Filters records by deal size
   - `filter_by_min_quantity()` - Filters high-volume orders
   - `get_sales_above_value()` - Filters high-value orders

   **Transformation Operations (using map):**
   - `transform_to_summary()` - Maps records to summary format
   - `average_price_by_product_line()` - Calculates averages

   **Statistical Analysis:**
   - `average_order_value()` - Calculates mean order value
   - `top_customers_by_revenue()` - Ranks customers
   - `quantity_by_product_line()` - Aggregates quantities

### How to Run Assignment 2

```bash
cd "assignment 2"
python3 sales_analysis.py
```

### Sample Output Assignment 2

```
================================================================================
COMPREHENSIVE SALES DATA ANALYSIS REPORT
Data Source: Kaggle Sample Sales Data
================================================================================

OVERALL METRICS
--------------------------------------------------------------------------------
Total Revenue: $10,032,628.85
Total Order Lines: 2,823
Unique Orders: 307
Average Order Value: $32,679.57

TOP 10 COUNTRIES BY REVENUE
--------------------------------------------------------------------------------
    1. USA                  $3,627,982.83
    2. Spain                $1,215,686.92
    3. France               $1,110,916.52
    4. Australia            $  630,623.10
    5. UK                   $  478,880.46
    6. Italy                $  374,674.31
    7. Finland              $  329,581.91
    8. Norway               $  307,463.70
    9. Singapore            $  288,488.41
   10. Denmark              $  245,637.15

REVENUE BY TERRITORY
--------------------------------------------------------------------------------
   EMEA            $4,979,272.41
   NA              $3,852,061.39
   APAC            $  746,121.83
   Japan           $  455,173.22

REVENUE BY PRODUCT LINE
--------------------------------------------------------------------------------
   Classic Cars              $3,919,615.66
   Vintage Cars              $1,903,150.84
   Motorcycles               $1,166,388.34
   Trucks and Buses          $1,127,789.84
   Planes                    $  975,003.57
   Ships                     $  714,437.13
   Trains                    $  226,243.47

REVENUE BY YEAR
--------------------------------------------------------------------------------
         2003 $3,516,979.54
         2004 $4,724,162.60
         2005 $1,791,486.71

REVENUE BY QUARTER (Last 8 Quarters)
--------------------------------------------------------------------------------
   2003-Q3         $  649,514.54
   2003-Q4         $1,860,005.09
   2004-Q1         $  833,730.68
   2004-Q2         $  766,260.73
   2004-Q3         $1,109,396.27
   2004-Q4         $2,014,774.92
   2005-Q1         $1,071,992.36
   2005-Q2         $  719,494.35

REVENUE BY DEAL SIZE
--------------------------------------------------------------------------------
   Medium          $6,087,432.24
   Small           $2,643,077.35
   Large           $1,302,119.26

TOP 10 CUSTOMERS BY REVENUE
--------------------------------------------------------------------------------
    1. Euro Shopping Channel                    $912,294.11
    2. Mini Gifts Distributors Ltd.             $654,858.06
    3. Australian Collectors, Co.               $200,995.41
    4. Muscle Machine Inc                       $197,736.94
    5. La Rochelle Gifts                        $180,124.90
    6. Dragon Souveniers, Ltd.                  $172,989.68
    7. Land of Toys Inc.                        $164,069.44
    8. The Sharp Gifts Warehouse                $160,010.27
    9. AV Stores, Co.                           $157,807.81
   10. Anna's Decorations, Ltd                  $153,996.13

QUANTITY SOLD BY PRODUCT LINE
--------------------------------------------------------------------------------
   Classic Cars                33,992 units
   Vintage Cars                21,069 units
   Motorcycles                 11,663 units
   Trucks and Buses            10,777 units
   Planes                      10,727 units
   Ships                        8,127 units
   Trains                       2,712 units

AVERAGE PRICE BY PRODUCT LINE
--------------------------------------------------------------------------------
   Classic Cars              $   87.34
   Motorcycles               $   83.00
   Planes                    $   81.74
   Ships                     $   83.86
   Trains                    $   75.65
   Trucks and Buses          $   87.53
   Vintage Cars              $   78.15

ORDER STATUS DISTRIBUTION
--------------------------------------------------------------------------------
   Shipped            2,617 orders
   Cancelled             60 orders
   Resolved              47 orders
   On Hold               44 orders
   In Process            41 orders
   Disputed              14 orders

ORDER COUNT BY TERRITORY
--------------------------------------------------------------------------------
   EMEA               1,407 orders
   NA                 1,074 orders
   APAC                 221 orders
   Japan                121 orders

HIGH VOLUME ORDERS (Quantity >= 45)
--------------------------------------------------------------------------------
   Order 10145: Motorcycles          Qty:  45 | $  3,746.70
   Order 10159: Motorcycles          Qty:  49 | $  5,205.27
   Order 10188: Motorcycles          Qty:  48 | $  5,512.32
   Order 10275: Motorcycles          Qty:  45 | $  4,177.35
   Order 10318: Motorcycles          Qty:  46 | $  4,358.04
   Order 10417: Motorcycles          Qty:  66 | $  7,516.08
   Order 10150: Classic Cars         Qty:  45 | $ 10,993.50
   Order 10206: Classic Cars         Qty:  47 | $  9,064.89
   Order 10304: Classic Cars         Qty:  47 | $ 10,172.70
   Order 10312: Classic Cars         Qty:  48 | $ 11,623.70

HIGH VALUE ORDERS (Sales >= $10,000)
--------------------------------------------------------------------------------
   Order 10150: Classic Cars         Dragon Souveniers, Ltd.        | $ 10,993.50
   Order 10304: Classic Cars         Auto Assoc. & Cie.             | $ 10,172.70
   Order 10312: Classic Cars         Mini Gifts Distributors Ltd.   | $ 11,623.70
   Order 10424: Classic Cars         Euro Shopping Channel          | $ 12,001.00
   Order 10403: Motorcycles          UK Collectables, Ltd.          | $ 11,886.60
   Order 10127: Classic Cars         Muscle Machine Inc             | $ 11,279.20
   Order 10247: Classic Cars         Suominen Souveniers            | $ 10,606.20
   Order 10407: Vintage Cars         The Sharp Gifts Warehouse      | $ 14,082.80
   Order 10322: Vintage Cars         Online Diecast Creations Co.   | $ 12,536.50
   Order 10412: Classic Cars         Euro Shopping Channel          | $ 11,887.80

SHIPPED ORDERS ANALYSIS
--------------------------------------------------------------------------------
   Total Shipped Orders: 2,617
   Shipped Revenue: $9,291,501.08
   Percentage of Total: 92.61%

DISPUTED ORDERS ANALYSIS
--------------------------------------------------------------------------------
   Total Disputed Orders: 14
   Disputed Revenue: $72,212.86
   Percentage of Total: 0.72%

LARGE DEALS ANALYSIS
--------------------------------------------------------------------------------
   Total Large Deals: 157
   Large Deals Revenue: $1,302,119.26
   Percentage of Total: 12.98%

USA MARKET ANALYSIS
--------------------------------------------------------------------------------
   Total USA Orders: 1,004
   USA Revenue: $3,627,982.83
   Percentage of Total: 36.16%

CLASSIC CARS ANALYSIS
--------------------------------------------------------------------------------
   Total Classic Cars Orders: 967
   Classic Cars Revenue: $3,919,615.66
   Percentage of Total: 39.07%

================================================================================
Analysis demonstrates functional programming with:
- Lambda expressions for filtering and transforming
- Reduce operations for aggregation
- Map operations for data transformation
- Stream operations for data processing
================================================================================
```

### Unit Tests Assignment 2

**Test File:** `test_sales_analysis.py`

**Total Tests:** 36

**Test Categories and Coverage:**

#### 1. Data Loading and Validation (3 tests)
- `test_data_loading` - Verifies 2,823 records loaded correctly
- `test_all_records_have_required_fields` - Validates all required fields present
- `test_sales_field_exists` - Ensures sales values are valid

#### 2. Functional Programming - Reduce Operations (2 tests)
- `test_functional_programming_total_revenue` - Tests reduce for total aggregation
- `test_reduce_operation` - Validates reduce implementation consistency

#### 3. Stream Operations - Filter (8 tests)
- `test_stream_operations_filter_by_country` - Filters by country
- `test_stream_operations_filter_by_territory` - Filters by territory
- `test_stream_operations_filter_by_product_line` - Filters by product
- `test_stream_operations_filter_by_status` - Filters by order status
- `test_filter_by_year` - Filters by year
- `test_filter_by_deal_size` - Filters by deal size
- `test_filter_chain_operations` - Tests chained filter operations
- `test_empty_filter_results` - Validates empty result handling

#### 4. Data Aggregation (7 tests)
- `test_data_aggregation_revenue_by_country` - Groups revenue by country
- `test_data_aggregation_revenue_by_territory` - Groups revenue by territory
- `test_data_aggregation_revenue_by_product_line` - Groups revenue by product
- `test_data_aggregation_revenue_by_year` - Temporal revenue grouping
- `test_data_aggregation_revenue_by_quarter` - Quarterly revenue grouping
- `test_data_aggregation_revenue_by_deal_size` - Groups by deal size
- `test_data_aggregation_quantity_by_product_line` - Quantity aggregation

#### 5. Lambda Expressions (3 tests)
- `test_lambda_expressions_filter_min_quantity` - Lambda for quantity filtering
- `test_lambda_expressions_filter_min_value` - Lambda for value filtering
- `test_lambda_expressions_transform` - Lambda for data transformation

#### 6. Statistical Analysis (3 tests)
- `test_average_price_calculation` - Average price by product line
- `test_average_order_value` - Mean order value calculation
- `test_top_customers_by_revenue` - Customer ranking

#### 7. Business Logic (4 tests)
- `test_shipped_orders` - Shipped status filtering
- `test_disputed_orders` - Disputed status filtering
- `test_large_deals` - Large deal filtering
- `test_top_product_lines_by_revenue` - Product line ranking

#### 8. Data Consistency (3 tests)
- `test_revenue_aggregation_consistency` - Validates aggregation accuracy
- `test_count_orders_by_status` - Status count validation
- `test_count_orders_by_territory` - Territory count validation

#### 9. Data Diversity (3 tests)
- `test_multiple_year_data` - Verifies multi-year coverage
- `test_territory_coverage` - Validates territory diversity
- `test_product_line_diversity` - Confirms product variety

**Running Tests:**

```bash
cd "assignment 2"
python3 -m unittest test_sales_analysis.py -v
```

**Expected Output:**

```
test_all_records_have_required_fields ... ok
test_average_order_value ... ok
test_average_price_calculation ... ok
test_count_orders_by_status ... ok
test_count_orders_by_territory ... ok
test_data_aggregation_quantity_by_product_line ... ok
test_data_aggregation_revenue_by_country ... ok
test_data_aggregation_revenue_by_deal_size ... ok
test_data_aggregation_revenue_by_product_line ... ok
test_data_aggregation_revenue_by_quarter ... ok
test_data_aggregation_revenue_by_territory ... ok
test_data_aggregation_revenue_by_year ... ok
test_data_loading ... ok
test_disputed_orders ... ok
test_empty_filter_results ... ok
test_filter_by_deal_size ... ok
test_filter_by_year ... ok
test_filter_chain_operations ... ok
test_functional_programming_total_revenue ... ok
test_lambda_expressions_filter_min_quantity ... ok
test_lambda_expressions_filter_min_value ... ok
test_lambda_expressions_transform ... ok
test_large_deals ... ok
test_multiple_year_data ... ok
test_product_line_diversity ... ok
test_reduce_operation ... ok
test_revenue_aggregation_consistency ... ok
test_sales_field_exists ... ok
test_shipped_orders ... ok
test_stream_operations_filter_by_country ... ok
test_stream_operations_filter_by_product_line ... ok
test_stream_operations_filter_by_status ... ok
test_stream_operations_filter_by_territory ... ok
test_territory_coverage ... ok
test_top_customers_by_revenue ... ok
test_top_product_lines_by_revenue ... ok

----------------------------------------------------------------------
Ran 36 tests in 0.020s

OK
```

---

## Testing

### Run All Tests

**Option 1: Using Shell Script**

```bash
cd build-challenge-intuit
./run_all_tests.sh
```

**Option 2: Manual Execution**

```bash
# From project root
cd "assignment 1"
python3 -m unittest test_producer_consumer.py -v

cd "../assignment 2"
python3 -m unittest test_sales_analysis.py -v
```

### Test Summary

| Assignment | Tests | Status | Execution Time |
|------------|-------|--------|----------------|
| Assignment 1 | 8 | All Pass | ~14 seconds |
| Assignment 2 | 36 | All Pass | ~0.02 seconds |
| **Total** | **44** | **All Pass** | **~14 seconds** |

---

## Verification Checklist

Use this checklist to verify everything is working correctly on your system.

### 1. File Structure Verification

```bash
cd build-challenge-intuit
find . -type f \( -name "*.py" -o -name "*.md" -o -name "*.txt" -o -name "*.csv" \) ! -path "*/__pycache__/*" | sort
```

**Expected Output:**
```
./README.md
./assignment 1/producer_consumer.py
./assignment 1/test_producer_consumer.py
./assignment 2/sales.csv
./assignment 2/sales_analysis.py
./assignment 2/test_sales_analysis.py
./requirements.txt
./run_all_tests.sh
```

### 2. Python Version Check

```bash
python3 --version
```

**Expected:** Python 3.8.0 or higher

### 3. Module Availability Check

```bash
python3 -c "import threading, queue, csv, functools, collections; print('All required modules available')"
```

**Expected Output:** `All required modules available`

### 4. CSV Data Verification

```bash
cd "assignment 2"
wc -l sales.csv
```

**Expected Output:** `2824 sales.csv` (2,823 data rows + 1 header row)

### 5. Assignment 1 Verification

```bash
cd "assignment 1"

# Run main program
python3 producer_consumer.py

# Run tests
python3 -m unittest test_producer_consumer.py
```

**Expected Results:**
- Producer and consumer threads run concurrently
- All 20 items transferred successfully
- 8 tests pass

### 6. Assignment 2 Verification

```bash
cd "assignment 2"

# Run main program
python3 sales_analysis.py

# Run tests
python3 -m unittest test_sales_analysis.py
```

**Expected Results:**
- Total revenue: $10,032,628.85
- 2,823 transactions analyzed
- 36 tests pass

### 7. Code Quality Verification

**Check Type Hints:**
```bash
grep -r "def.*-> " "assignment 1"/*.py "assignment 2"/*.py | wc -l
```
**Expected:** Multiple matches (all functions have return type hints)

**Check Functional Programming Features:**
```bash
cd "assignment 2"
grep -E "(reduce|lambda|map\(|filter\()" sales_analysis.py
```
**Expected:** Multiple occurrences of each functional programming construct

**Check Threading Features:**
```bash
cd "assignment 1"
grep -E "(threading\.Thread|queue\.Queue|threading\.Lock|threading\.Event)" producer_consumer.py
```
**Expected:** All threading constructs present

### 8. Requirements Verification

#### Assignment 1 Requirements
- [x] Thread synchronization implemented
- [x] Concurrent programming demonstrated
- [x] Blocking queue used
- [x] Wait/Notify mechanism (threading.Event)
- [x] Producer-consumer pattern working correctly
- [x] Comprehensive unit tests (8 tests)

#### Assignment 2 Requirements
- [x] Functional programming paradigm
- [x] Stream operations (map, filter, reduce)
- [x] Data aggregation and grouping
- [x] Lambda expressions throughout
- [x] CSV data processing
- [x] Multiple analytical queries
- [x] Comprehensive unit tests (36 tests)

---

## Technical Implementation

### Assignment 1: Threading Concepts

**Threading Module Usage:**
```python
import threading
import queue
```

**Key Implementations:**

1. **Thread Creation:**
   ```python
   producer_thread = threading.Thread(target=self.producer, name="ProducerThread")
   consumer_thread = threading.Thread(target=self.consumer, name="ConsumerThread")
   ```

2. **Blocking Queue:**
   ```python
   self.shared_queue: queue.Queue = queue.Queue(maxsize=buffer_size)
   ```

3. **Thread Synchronization:**
   ```python
   self.lock: threading.Lock = threading.Lock()
   with self.lock:
       self.destination_container.append(item)
   ```

4. **Wait/Notify Mechanism:**
   ```python
   self.producer_finished: threading.Event = threading.Event()
   self.producer_finished.set()  # Signal
   self.producer_finished.is_set()  # Check
   ```

### Assignment 2: Functional Programming Concepts

**Functional Module Usage:**
```python
from functools import reduce
from collections import defaultdict
```

**Key Implementations:**

1. **Reduce Operation:**
   ```python
   def total_revenue(self) -> float:
       return reduce(lambda acc, record: acc + record.sales, self.sales_data, 0.0)
   ```

2. **Filter with Lambda:**
   ```python
   def filter_by_country(self, country: str) -> List[SalesRecord]:
       return list(filter(lambda record: record.country == country, self.sales_data))
   ```

3. **Map Operation:**
   ```python
   def transform_to_summary(self) -> List[Dict[str, Any]]:
       return list(map(
           lambda record: {
               'order_number': record.order_number,
               'product_line': record.product_line,
               'sales': record.sales
           },
           self.sales_data
       ))
   ```

4. **Data Aggregation:**
   ```python
   def revenue_by_country(self) -> Dict[str, float]:
       country_revenue: Dict[str, float] = defaultdict(float)
       for record in self.sales_data:
           country_revenue[record.country] += record.sales
       return dict(sorted(country_revenue.items(), key=lambda x: x[1], reverse=True))
   ```

### Code Quality Standards

**Type Hints:**
- All functions have explicit return type annotations
- All parameters have type annotations
- No use of `any` type unless necessary

**Example:**
```python
def filter_by_country(self, country: str) -> List[SalesRecord]:
    return list(filter(lambda record: record.country == country, self.sales_data))
```

**Code Organization:**
- Classes for data encapsulation
- Methods grouped by functionality
- Clear separation of concerns
- Minimal comments (self-documenting code)

---

## Performance Metrics

### Assignment 1
- Processes 20 items through producer-consumer pipeline
- Demonstrates concurrent execution with configurable buffer size
- Execution time: ~14 seconds (includes intentional sleep delays for demonstration)

### Assignment 2
- Processes 2,823 sales records
- Performs 15+ different aggregations
- Handles 25 fields per record
- Generates comprehensive report in < 1 second
- Memory efficient with streaming operations

---

## Additional Notes

### Dependencies
This project uses only Python's standard library:
- `threading` - For concurrent programming (Assignment 1)
- `queue` - For thread-safe queue operations (Assignment 1)
- `csv` - For CSV file parsing (Assignment 2)
- `functools` - For reduce operations (Assignment 2)
- `collections` - For defaultdict (Assignment 2)
- `typing` - For type hints (Both assignments)
- `unittest` - For testing (Both assignments)

No external package installation required.

### Code Style
- Follows PEP 8 guidelines
- Uses type hints throughout
- Self-documenting code with minimal comments
- Functional programming paradigms in Assignment 2
- Thread-safe operations in Assignment 1

### Testing Philosophy
- Comprehensive coverage of all methods
- Tests for edge cases and error conditions
- Validation of functional programming concepts
- Verification of threading synchronization
- Data integrity checks

---

## Quick Start Guide

For a quick verification that everything works:

```bash
# 1. Navigate to project
cd build-challenge-intuit

# 2. Run Assignment 1
cd "assignment 1"
python3 producer_consumer.py
python3 -m unittest test_producer_consumer.py

# 3. Run Assignment 2
cd "../assignment 2"
python3 sales_analysis.py
python3 -m unittest test_sales_analysis.py

# 4. Verify all tests pass
cd ..
./run_all_tests.sh
```

---

## Summary

This implementation demonstrates:

**Assignment 1:**
- Mastery of concurrent programming
- Thread synchronization techniques
- Producer-consumer design pattern
- Thread-safe data structures
- 8 comprehensive unit tests

**Assignment 2:**
- Functional programming proficiency
- Stream operations (map, filter, reduce)
- Lambda expressions
- Complex data aggregation
- Real-world data analysis
- 36 comprehensive unit tests

**Total:** 44 unit tests, all passing, with comprehensive coverage of all requirements.

---

## Author

Solution implemented for Intuit Build Challenge

**Dataset Attribution:** Sample Sales Data from Kaggle (https://www.kaggle.com/datasets/kyanyoga/sample-sales-data/data)
