# Data Warehouse and Business Intelligence Platform

## Overview

This project implements an end-to-end Data Warehouse and Business Intelligence (BI) solution for analyzing sales data from Europe Sales Records. The system uses ETL (Extract, Transform, Load) processes to integrate and transform raw sales data into a centralized Data Warehouse designed using a Star Schema. Interactive Power BI dashboards are used to generate business insights and support data-driven decision-making.

---

## Objectives

* Design a Data Warehouse using Star Schema architecture.
* Implement ETL processes for data extraction, transformation, and loading.
* Create Fact and Dimension tables for efficient analytical processing.
* Perform sales and profitability analysis using SQL queries.
* Develop interactive Power BI dashboards for business intelligence reporting.

---

## Dataset

**Dataset:** Europe Sales Records

### Features

* Region
* Country
* Item Type
* Sales Channel
* Order Priority
* Order Date
* Order ID
* Ship Date
* Units Sold
* Unit Price
* Unit Cost
* Total Revenue
* Total Cost
* Total Profit

---

## Technology Stack

### Programming Language

* Python

### Database

* PostgreSQL

### Libraries

* Pandas
* SQLAlchemy
* Psycopg2

### Business Intelligence

* Power BI

### Development Environment

* VS Code
* pgAdmin 4

---

## Data Warehouse Architecture

The project follows a Star Schema design.

### Fact Table

**fact_sales**

* Sales_ID
* Product_ID
* Country_ID
* Channel_ID
* Priority_ID
* Date_ID
* Units Sold
* Total Revenue
* Total Cost
* Total Profit

### Dimension Tables

#### dim_product

* Product_ID
* Item Type

#### dim_country

* Country_ID
* Country
* Region

#### dim_channel

* Channel_ID
* Sales Channel

#### dim_priority

* Priority_ID
* Order Priority

#### dim_date

* Date_ID
* Date
* Day
* Month
* Quarter
* Year

---

## ETL Process

### Extract

* Read sales data from CSV file.

### Transform

* Remove duplicate records.
* Convert date fields into datetime format.
* Generate surrogate keys for dimension tables.
* Create Fact and Dimension tables.

### Load

* Load transformed data into PostgreSQL Data Warehouse.

---

## Power BI Dashboard

The dashboard provides:

### KPI Cards

* Total Revenue
* Total Profit
* Units Sold

### Visualizations

* Revenue by Country
* Profit by Product Category
* Sales Channel Analysis
* Monthly Revenue Trends
* Regional Performance Analysis

### Filters

* Year
* Country
* Product Category

---

## Project Workflow

1. Load raw sales dataset.
2. Perform ETL operations using Python.
3. Create Fact and Dimension tables.
4. Load data into PostgreSQL.
5. Execute analytical SQL queries.
6. Connect PostgreSQL to Power BI.
7. Build interactive dashboards and reports.

---

## Key Insights Generated

* Top-performing countries by revenue.
* Most profitable product categories.
* Online vs Offline sales comparison.
* Monthly and yearly sales trends.
* Regional revenue distribution.

---

## Future Enhancements

* Real-time data integration.
* Automated ETL scheduling using Apache Airflow.
* Predictive sales forecasting using Machine Learning.
* Cloud deployment using AWS or Azure.

---

## Author

Vyshnavi Challa

B.Tech - CSE (AI & ML)

Vasavi College of Engineering
