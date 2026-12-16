# Sales Data Analysis Pipeline

A beginner-friendly **ETL (Extract, Transform, Load) Data Engineering project** that extracts sales records from CSV files, cleans and transforms the data using Python and Pandas, and loads the processed records into a MySQL database for SQL-based analysis.

[![Architecture diagram of jaiganesh2108/sales_data_analysis_pipeline](https://gitdiagram.com/jaiganesh2108/sales_data_analysis_pipeline/diagram.png)](https://gitdiagram.com/jaiganesh2108/sales_data_analysis_pipeline?utm_source=readme&utm_medium=picture)

## Work Flow Diagram

<img width="800" height="600" alt="jaiganesh2108-Sales_Data_Analysis_Pipeline-diagram" src="https://github.com/user-attachments/assets/d0a3e271-50c6-4cbb-bdec-3a14ed3ecd39" />


## Project Overview

The Sales Data Analysis Pipeline demonstrates how raw sales data can be processed and converted into structured, analysis-ready data using Python and MySQL.

The pipeline handles data extraction, data cleaning, duplicate removal, missing-value handling, data transformation, and database loading.

## Architecture

```text
        Raw Sales Data
           (CSV)
             |
             v
       Extract Data
          Python
             |
             v
      Transform Data
          Pandas
             |
             v
       Cleaned Data
             |
             v
        Load Data
        SQLAlchemy
             |
             v
       MySQL Database
             |
             v
       SQL Analysis
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data cleaning and transformation |
| MySQL | Relational database storage |
| SQLAlchemy | Python–MySQL connectivity |
| PyMySQL | MySQL database driver |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control |

## Project Structure

```text
sales-data-pipeline/
│
├── data/
│   └── sales.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ETL Workflow

### 1. Extract

- Reads raw sales records from CSV files.
- Uses Pandas to load data into a DataFrame.
- Extracts 50,000 sales records from the source dataset.

### 2. Transform

Performs data cleaning and transformation operations:

- Removes duplicate records.
- Handles missing values.
- Converts columns into appropriate data types.
- Removes records with missing critical information.
- Validates numerical values.
- Handles missing regions.
- Calculates total sales amount.

**Sales Calculation:**

```python
total_amount = quantity * unit_price
```

### 3. Load

- Connects Python to MySQL using SQLAlchemy and PyMySQL.
- Stores the cleaned sales data in a MySQL database.
- Uses Pandas `to_sql()` to insert records.
- Uses a full-refresh loading strategy for each pipeline execution.

## Database Schema

**Database:** `sales_db`

**Table:** `sales`

| Column | Data Type | Description |
|---|---|---|
| order_id | VARCHAR(30) | Unique order identifier |
| order_date | DATE | Date of order |
| customer_id | VARCHAR(30) | Customer identifier |
| product | VARCHAR(100) | Product name |
| quantity | INT | Number of products |
| unit_price | DECIMAL(12,2) | Price per unit |
| region | VARCHAR(100) | Sales region |
| total_amount | DECIMAL(14,2) | Total order amount |

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- MySQL Server
- Git
- Basic knowledge of Python and SQL

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd sales-data-pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux / WSL Ubuntu:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create the database:

```sql
CREATE DATABASE sales_db;
```

Select the database:

```sql
USE sales_db;
```

Create the sales table:

```sql
CREATE TABLE sales (
    order_id VARCHAR(30) PRIMARY KEY,
    order_date DATE,
    customer_id VARCHAR(30),
    product VARCHAR(100),
    quantity INT,
    unit_price DECIMAL(12,2),
    region VARCHAR(100),
    total_amount DECIMAL(14,2)
);
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=sales_db
```

Replace the values with your MySQL credentials.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### 6. Run the Pipeline

```bash
python main.py
```

## Sample SQL Analysis

After successfully loading the data into MySQL, execute the following queries.

**1. Total Sales Revenue**

```sql
SELECT SUM(total_amount) AS total_revenue
FROM sales;
```

**2. Total Number of Orders**

```sql
SELECT COUNT(*) AS total_orders
FROM sales;
```

**3. Revenue by Product**

```sql
SELECT
    product,
    SUM(total_amount) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
```

**4. Revenue by Region**

```sql
SELECT
    region,
    SUM(total_amount) AS regional_revenue
FROM sales
GROUP BY region
ORDER BY regional_revenue DESC;
```

**5. Average Order Value**

```sql
SELECT AVG(total_amount) AS average_order_value
FROM sales;
```

**6. Best-Selling Product**

```sql
SELECT
    product,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 1;
```

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Understanding the ETL process.
- Working with CSV datasets using Pandas.
- Handling missing and duplicate records.
- Performing data validation and transformation.
- Connecting Python applications with MySQL.
- Designing relational database schemas.
- Writing SQL queries for business analysis.
- Building a modular Python data pipeline.

## Future Improvements

- Implement incremental data loading.
- Integrate Apache Airflow for workflow orchestration.
- Add logging and exception handling.
- Implement automated data-quality checks.
- Integrate Apache Spark for large-scale data processing.
- Build a sales analytics dashboard using Power BI.


---

**Project:** Sales Data Analysis Pipeline  
**Domain:** Data Engineering  
**Level:** Beginner  
**Core Concepts:** Python | Pandas | ETL | MySQL | SQL
