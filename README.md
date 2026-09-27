# Logistics Delivery Performance & Cost Analytics

## 📌 Project Overview

**Logistics Delivery Performance & Cost Analytics** is a beginner-to-intermediate **Data Analytics and Business Analytics** project designed to analyze logistics operations, delivery performance, shipment delays, warehouse processing, transportation costs, delivery partners, and customer experience.

The project transforms raw logistics data into meaningful business insights using **Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, and Streamlit**.

The project does **not** use Machine Learning. It focuses on data cleaning, exploratory data analysis, KPI analysis, statistical analysis, visualization, business insights, and dashboard development.

---

## 🎯 Business Problem

A logistics company collects information about customer orders, warehouses, shipments, transportation modes, delivery partners, delivery dates, and logistics costs.

However, management needs a clear analytical view to answer questions such as:

* How many orders are delivered on time?
* How many orders are delayed?
* Which routes experience more delays?
* Which warehouses take longer to process shipments?
* Which transportation modes are expensive?
* How do delivery partners perform?
* What is the average logistics cost?
* Which areas require operational attention?
* What actions can improve delivery performance and cost control?

This project analyzes the available logistics data to answer these business questions and provide data-supported recommendations.

---

## 🎯 Project Objectives

The main objectives of this project are:

1. Understand the logistics business requirements.
2. Load and understand the raw dataset.
3. Identify data-quality issues.
4. Clean and validate the logistics data.
5. Build a reusable data-cleaning pipeline.
6. Perform Exploratory Data Analysis (EDA).
7. Calculate important business KPIs.
8. Analyze delivery and delay performance.
9. Analyze routes and warehouses.
10. Analyze transportation modes and delivery partners.
11. Analyze logistics costs.
12. Study customer ratings, returns, and damages.
13. Create meaningful visualizations.
14. Generate business insights.
15. Provide actionable recommendations.
16. Build an interactive Streamlit dashboard.

---

## 🛠️ Technology Stack

### Programming Language

* Python

### Data Analysis

* Pandas
* NumPy

### Data Visualization

* Matplotlib
* Seaborn

### Development

* Jupyter Notebook
* VS Code

### Dashboard

* Streamlit

### Testing

* Pytest

### Data Format

* CSV

---

## 📂 Project Structure

```text
logistics_delivery_analytics/
│
├── data/
│   ├── raw/
│   │   └── logistics_data.csv
│   │
│   └── cleaned/
│       └── logistics_cleaned.csv
│
├── notebooks/
│   └── logistics_analysis.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── business_analysis.py
│   └── visualization.py
│
├── app/
│   └── streamlit_app.py
│
├── reports/
│   └── business_report.md
│
├── tests/
│   └── test_pipeline.py
│
├── run_pipeline.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

The primary dataset is:

```text
logistics_data.csv
```

The dataset contains logistics order and shipment records.

### Main Columns

| Column                       | Description                      |
| ---------------------------- | -------------------------------- |
| `order_id`                   | Unique order identifier          |
| `customer_id`                | Customer identifier              |
| `order_date`                 | Order creation date              |
| `warehouse`                  | Warehouse handling the order     |
| `origin_city`                | Shipment origin                  |
| `destination_city`           | Delivery destination             |
| `distance_km`                | Delivery distance                |
| `product_category`           | Product category                 |
| `quantity`                   | Number of items                  |
| `weight_kg`                  | Shipment weight                  |
| `shipping_mode`              | Transportation method            |
| `delivery_partner`           | Delivery company/partner         |
| `shipping_cost`              | Transportation cost              |
| `fuel_cost`                  | Fuel-related cost                |
| `warehouse_processing_hours` | Warehouse processing time        |
| `dispatch_date`              | Shipment dispatch date           |
| `expected_delivery_date`     | Expected delivery date           |
| `actual_delivery_date`       | Actual delivery date             |
| `delivery_status`            | Delivered, Delayed, or Cancelled |
| `customer_rating`            | Customer rating                  |
| `damage_flag`                | Shipment damage indicator        |
| `return_flag`                | Shipment return indicator        |

---

## 🧹 Data Cleaning

The project uses a reusable data-cleaning pipeline.

The cleaning process includes:

* Handling missing values
* Removing duplicate records
* Cleaning text columns
* Converting date columns
* Validating numeric columns
* Applying business rules
* Creating derived columns
* Saving the cleaned dataset

### Derived Columns

The following columns are created:

#### Delivery Days

```text
delivery_days = actual_delivery_date - dispatch_date
```

#### Delay Days

```text
delay_days = actual_delivery_date - expected_delivery_date
```

* `delay_days <= 0` → On Time
* `delay_days > 0` → Delayed

#### Cost Per KM

```text
cost_per_km = shipping_cost / distance_km
```

Zero-distance cases are handled safely.

#### Total Logistics Cost

```text
total_logistics_cost = shipping_cost + fuel_cost
```

#### On-Time Flag

```text
1 → On Time
0 → Delayed
```

---

## 🔄 Data Cleaning Pipeline

The project follows this pipeline:

```text
Raw Data
   ↓
Load Data
   ↓
Check Data Quality
   ↓
Handle Missing Values
   ↓
Remove Duplicates
   ↓
Clean Text
   ↓
Clean Dates
   ↓
Validate Numeric Values
   ↓
Validate Business Rules
   ↓
Create Derived Columns
   ↓
Save Cleaned Data
   ↓
Business-Ready Data
```

Run the pipeline using:

```bash
python run_pipeline.py
```

Expected output:

```text
Loading raw data...
Checking data quality...
Cleaning data...
Applying business rules...
Creating derived columns...
Saving cleaned data...
Pipeline completed successfully.
```

---

## 📈 Exploratory Data Analysis

The project performs three levels of EDA.

### 1. Univariate Analysis

Examples:

* Distance distribution
* Weight distribution
* Shipping cost distribution
* Customer rating distribution
* Delivery status
* Shipping mode
* Warehouse

Visualizations include:

* Histograms
* Box plots
* Count plots
* Bar charts

### 2. Bivariate Analysis

Examples:

* Distance vs Delivery Days
* Shipping Cost vs Distance
* Warehouse vs Delay
* Shipping Mode vs Cost
* Partner vs Delivery Time
* Delivery Status vs Customer Rating

### 3. Multivariate Analysis

Examples:

* Warehouse + Shipping Mode + Delay
* Partner + Cost + Delivery Status
* Route + Cost + Delivery Time

---

## 📊 Business Questions

The analysis answers questions related to:

### Delivery Performance

* How many total orders exist?
* How many orders were delivered?
* How many orders were delayed?
* What is the on-time delivery percentage?
* What is the average delivery time?
* What is the average delay?

### Route Analysis

* Which routes handle the most shipments?
* Which routes have the highest average delay?
* Which routes have the highest delivery cost?
* Which routes have the highest cost per kilometer?

### Warehouse Analysis

* Which warehouse processes the most orders?
* Which warehouse has the highest average processing time?
* Which warehouse has the highest delay percentage?

### Transportation Analysis

* Which shipping mode is used most frequently?
* Which shipping mode has the highest average cost?
* Which shipping mode has the highest average delivery time?
* Which shipping mode has the highest delay percentage?

### Delivery Partner Analysis

* Which partner handles the most shipments?
* Which partner has the highest on-time percentage?
* Which partner has the highest average shipping cost?
* Which partner has the highest damage rate?

### Cost Analysis

* What is the total logistics cost?
* What is the average logistics cost per order?
* What is the average shipping cost?
* What is the total fuel cost?
* How does cost change by route, warehouse, mode, and partner?

### Customer Analysis

* What is the average customer rating?
* Does customer rating differ across delivery status?
* What percentage of shipments are returned?
* What percentage of shipments are damaged?

---

## 📌 Key Performance Indicators (KPIs)

The project calculates the following KPIs:

| KPI                     | Description                                 |
| ----------------------- | ------------------------------------------- |
| Total Orders            | Number of unique orders                     |
| Total Delivered         | Number of delivered orders                  |
| Total Delayed           | Number of delayed orders                    |
| On-Time Delivery %      | On-time deliveries / delivered orders × 100 |
| Average Delivery Days   | Average delivery duration                   |
| Average Delay Days      | Average delay for delayed shipments         |
| Average Shipping Cost   | Total shipping cost / number of orders      |
| Total Shipping Cost     | Total transportation cost                   |
| Total Fuel Cost         | Total fuel-related cost                     |
| Total Logistics Cost    | Shipping cost + fuel cost                   |
| Average Logistics Cost  | Average total logistics cost per order      |
| Average Cost per KM     | Average shipping cost per kilometer         |
| Damage Rate             | Damaged shipments / total shipments × 100   |
| Return Rate             | Returned shipments / total shipments × 100  |
| Average Customer Rating | Average customer rating                     |

---

## 📊 Visualizations

The project includes visualizations for:

### Delivery

* Delivery status distribution
* Monthly order trend
* Monthly delivery performance

### Delay

* Delay by warehouse
* Delay by shipping mode
* Delay by route
* Delay distribution

### Cost

* Cost by shipping mode
* Cost by route
* Cost trend

### Warehouse

* Orders by warehouse
* Processing time by warehouse

### Delivery Partner

* Shipments by partner
* Partner delivery performance
* Partner cost comparison

### Customer

* Customer rating distribution
* Rating by delivery status

---

## 📉 Statistical Analysis

Basic statistical analysis is performed using:

* Mean
* Median
* Mode
* Variance
* Standard deviation
* Correlation

Relationships analyzed include:

* Distance vs Delivery Days
* Distance vs Shipping Cost
* Weight vs Shipping Cost
* Processing Hours vs Delay Days

Correlation analysis can be performed using:

```python
df.corr(numeric_only=True)
```

---

## 📊 Streamlit Dashboard

The project includes an interactive Streamlit dashboard.

Run the dashboard with:

```bash
streamlit run app/streamlit_app.py
```

### Dashboard Sections

#### Executive Overview

Displays:

* Total Orders
* Delivered Orders
* Delayed Orders
* On-Time %
* Average Delivery Days
* Total Logistics Cost
* Average Logistics Cost

#### Delivery Analysis

* Delivery status
* Monthly delivery trend
* Delay analysis

#### Route Analysis

* Top routes
* Route delays
* Route costs

#### Warehouse Analysis

* Orders by warehouse
* Processing time
* Delay percentage

#### Cost Analysis

* Total cost
* Average cost
* Cost by mode
* Cost by route
* Cost trend

#### Partner Analysis

* Partner shipments
* Partner delay percentage
* Partner cost
* Partner damage rate

### Dashboard Filters

The sidebar provides filters for:

* Warehouse
* Origin City
* Destination City
* Shipping Mode
* Delivery Partner
* Delivery Status
* Order Date

---

## 🧪 Testing

Basic tests are included using Pytest.

Run tests with:

```bash
pytest
```

The project tests:

* Data loading
* Duplicate removal
* Derived column creation
* Data cleaning
* KPI calculations
* On-time percentage
* Cleaned file creation

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project directory

```bash
cd logistics_delivery_analytics
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

### Run the Data Cleaning Pipeline

```bash
python run_pipeline.py
```

This generates:

```text
data/cleaned/logistics_cleaned.csv
```

### Run the Jupyter Notebook

```bash
jupyter notebook
```

Open:

```text
notebooks/logistics_analysis.ipynb
```

Run the notebook from beginning to end.

### Run the Streamlit Dashboard

```bash
streamlit run app/streamlit_app.py
```

---

## 💡 Key Insights

The final insights are generated from the actual cleaned logistics dataset.

The analysis focuses on identifying:

* Delivery performance patterns
* Major delay areas
* Route-level issues
* Warehouse processing patterns
* Transportation cost differences
* Delivery partner performance
* Customer experience patterns
* Return and damage patterns

The project follows the format:

```text
Finding
   ↓
Business Meaning
   ↓
Recommendation
```

Insights should be based on evidence from the analyzed data rather than assumptions.

---

## 💼 Business Recommendations

Recommendations should be created from the actual analysis results.

Potential areas for operational improvement include:

* Investigating warehouses with higher delay percentages.
* Reviewing warehouse processing times.
* Monitoring routes with consistently higher delays.
* Reviewing transportation modes with higher costs.
* Comparing delivery partner performance.
* Monitoring damaged and returned shipments.
* Reviewing cost per kilometer across routes.
* Improving dispatch and shipment handoff processes.
* Monitoring customer ratings alongside delivery performance.

---

## 🔮 Future Improvements

Possible future improvements include:

1. Add automated report generation.
2. Add more interactive dashboard filters.
3. Add advanced time-series analysis.
4. Add automated data-quality monitoring.
5. Add database integration.
6. Add scheduled dashboard data refresh.
7. Improve dashboard UI and usability.
8. Add additional operational KPIs.

Machine Learning and prediction models are outside the scope of the current assignment.

---

## 📚 Project Learning Outcomes

This project provides practical experience with:

* Python
* Pandas
* NumPy
* Data Cleaning
* Reusable Functions
* Data Pipelines
* Exploratory Data Analysis
* Statistics
* Data Visualization
* KPI Analysis
* Business Analysis
* Business Insights
* Business Recommendations
* Streamlit Dashboard Development
* Basic Testing

The main learning outcome is understanding how a Data Analyst uses data to answer business questions and communicate evidence clearly to decision makers.

---

## 👩‍💻 Author

**Nandini Vasireddy**

**Project:** Logistics Delivery Performance & Cost Analytics

**Role:** Data Analyst / Business Analyst

**Focus:** Data Analytics + Business Analytics
