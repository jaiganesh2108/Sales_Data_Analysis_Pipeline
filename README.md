# 📊 Sales Data Analysis Pipeline

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-ETL-150458?logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen)

A beginner-friendly **ETL (Extract, Transform, Load)** data engineering project. It reads **50,000 raw sales records** from a CSV file, cleans and transforms them with **Python and Pandas**, and loads the result into a **MySQL** database, ready for SQL-based business analysis.

> **In one line:** `sales.csv` → clean with Pandas → load into MySQL → answer business questions with SQL.

---

## ✨ Features

- **Modular design:** separate `extract`, `transform`, and `load` modules, orchestrated by `main.py`
- **Data cleaning:** duplicate removal, missing-value handling, type conversion, and numeric validation
- **Derived metric:** automatically calculates `total_amount = quantity × unit_price`
- **Secure configuration:** database credentials are kept in a `.env` file, never in code
- **Full-refresh loading:** every run produces a fresh, consistent table
- **Analysis-ready:** includes six sample SQL queries for common sales KPIs

---

## 🏗 Architecture

![Architecture diagram](https://gitdiagram.com/jaiganesh2108/sales_data_analysis_pipeline/diagram.png)

```mermaid
flowchart TD
    A[(Raw Sales Data<br/>sales.csv)] --> B[Extract<br/>Python + Pandas]
    B --> C[Transform<br/>Clean, validate, calculate]
    C --> D[Cleaned DataFrame]
    D --> E[Load<br/>SQLAlchemy + PyMySQL]
    E --> F[(MySQL<br/>sales_db.sales)]
    F --> G[SQL Analysis]
```

---

## 🛠 Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Pipeline development |
| **Pandas** | Data cleaning and transformation |
| **MySQL** | Relational database storage |
| **SQLAlchemy** | Python–MySQL connectivity |
| **PyMySQL** | MySQL database driver |
| **python-dotenv** | Environment variable management |
| **Git & GitHub** | Version control |

---

## 📁 Project Structure

```text
sales-data-pipeline/
├── data/
│   └── sales.csv          # Raw input data
├── src/
│   ├── extract.py         # Reads CSV into a DataFrame
│   ├── transform.py       # Cleans and enriches the data
│   └── load.py            # Writes data to MySQL
├── main.py                # Runs the full pipeline
├── requirements.txt       # Python dependencies
├── .env                   # Database credentials (not committed)
├── .gitignore
└── README.md
```

---

## 🔄 How the ETL Works

### 1. Extract
- Reads raw sales records from the CSV file into a Pandas DataFrame
- Source dataset contains **50,000 records**

### 2. Transform

| Step | What it does |
|---|---|
| Remove duplicates | Drops repeated records |
| Handle missing values | Fills or drops nulls depending on the column |
| Drop incomplete records | Removes rows missing critical information |
| Fix data types | Converts columns to proper types (dates, integers, decimals) |
| Validate numbers | Ensures quantity and price values are valid |
| Handle missing regions | Standardises blank or missing regions |
| Calculate totals | Adds the `total_amount` column |

```python
total_amount = quantity * unit_price
```

### 3. Load
- Connects to MySQL via **SQLAlchemy** and **PyMySQL**
- Inserts the cleaned data with Pandas `to_sql()`
- Uses a **full-refresh** strategy: each run reloads the table from scratch

---

## 🗄 Database Schema

**Database:** `sales_db`  |  **Table:** `sales`

| Column | Type | Description |
|---|---|---|
| `order_id` 🔑 | `VARCHAR(30)` | Unique order identifier (primary key) |
| `order_date` | `DATE` | Date of order |
| `customer_id` | `VARCHAR(30)` | Customer identifier |
| `product` | `VARCHAR(100)` | Product name |
| `quantity` | `INT` | Number of units |
| `unit_price` | `DECIMAL(12,2)` | Price per unit |
| `region` | `VARCHAR(100)` | Sales region |
| `total_amount` | `DECIMAL(14,2)` | `quantity × unit_price` |

---

## 🚀 Quick Start

### Prerequisites

- Python **3.10+**
- MySQL Server (running locally or remotely)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/jaiganesh2108/sales_data_analysis_pipeline.git
cd sales_data_analysis_pipeline
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

| OS | Command |
|---|---|
| Windows | `venv\Scripts\activate` |
| Linux / macOS / WSL | `source venv/bin/activate` |

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up MySQL

```sql
CREATE DATABASE sales_db;
USE sales_db;

CREATE TABLE sales (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE,
    customer_id  VARCHAR(30),
    product      VARCHAR(100),
    quantity     INT,
    unit_price   DECIMAL(12,2),
    region       VARCHAR(100),
    total_amount DECIMAL(14,2)
);
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=sales_db
```

> ⚠️ **Never commit your `.env` file.** Make sure it is listed in `.gitignore`.

### 6. Run the pipeline

```bash
python main.py
```

### 7. Verify the load

```sql
SELECT COUNT(*) FROM sales;
```

---

## 📈 Sample SQL Analysis

Once the data is loaded, try these queries in MySQL.

**1. Total revenue**
```sql
SELECT SUM(total_amount) AS total_revenue
FROM sales;
```

**2. Total number of orders**
```sql
SELECT COUNT(*) AS total_orders
FROM sales;
```

**3. Revenue by product**
```sql
SELECT product, SUM(total_amount) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
```

**4. Revenue by region**
```sql
SELECT region, SUM(total_amount) AS regional_revenue
FROM sales
GROUP BY region
ORDER BY regional_revenue DESC;
```

**5. Average order value**
```sql
SELECT AVG(total_amount) AS average_order_value
FROM sales;
```

**6. Best-selling product (by units)**
```sql
SELECT product, SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 1;
```

---

## 🧰 Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `Access denied for user` | Wrong credentials in `.env` | Check `DB_USER` and `DB_PASSWORD` |
| `Can't connect to MySQL server` | MySQL not running or wrong host/port | Start the MySQL service; verify `DB_HOST` and `DB_PORT` |
| `Unknown database 'sales_db'` | Database not created | Run `CREATE DATABASE sales_db;` |
| `ModuleNotFoundError` | Virtual environment not active or dependencies missing | Activate `venv`, then run `pip install -r requirements.txt` |
| `FileNotFoundError: data/sales.csv` | Running from the wrong folder | Run `python main.py` from the project root |

---

## 🎓 What I Learned

- Understanding the end-to-end ETL process
- Working with CSV datasets using Pandas
- Handling missing and duplicate records
- Performing data validation and transformation
- Connecting Python applications to MySQL
- Designing relational database schemas
- Writing SQL queries for business analysis
- Structuring a modular Python data pipeline

---

## 🗺 Roadmap

- [ ] Incremental data loading
- [ ] Logging and exception handling
- [ ] Automated data-quality checks
- [ ] Workflow orchestration with Apache Airflow
- [ ] Large-scale processing with Apache Spark
- [ ] Sales analytics dashboard in Power BI

---

## 👤 Author

**Jaiganesh** · [GitHub](https://github.com/jaiganesh2108)

If you found this project useful, consider giving it a ⭐

---

**Domain:** Data Engineering · **Level:** Beginner · **Core concepts:** Python | Pandas | ETL | MySQL | SQL
