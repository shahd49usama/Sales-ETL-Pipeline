# Sales ETL Pipeline

This project uses Python to extract, clean and merge sales data from different sources. The final data is stored in SQL Server and displayed in a Flask dashboard.

## Data Sources

- `customers.csv`
- `orders.parquet`
- Products data from an online CSV file

## Tools

- Python and Jupyter Notebook
- Pandas and PyArrow
- SQL Server and PyODBC
- Flask
- HTML, CSS and Chart.js

## ETL Process

### Extract

Read customers, orders and products data using Pandas.

### Transform

- Remove duplicate records.
- Standardize city names and fill missing emails.
- Validate customer age (18 or older).
- Create the `full_name` column.
- Fix duplicate customer IDs in orders and remove orders with invalid customer IDs.
- Merge the three tables.
- Calculate `total_amount` by multiplying quantity by unit price.

### Load

Create the `Sales` table and insert the final data into SQL Server.

## Dashboard

The dashboard displays total sales, total orders, total customers, sales by product, sales by customer and a sales details table.

## Results

| Metric | Value |
| --- | ---: |
| Total Sales | 109,400 |
| Total Orders | 8 |
| Total Customers | 3 |

## How to Run

1. Install the required libraries:

   ```bash
   pip install pandas pyarrow pyodbc flask
   ```

2. Create a database named `SalesDB` in SQL Server. The project uses `localhost`, Windows Authentication and ODBC Driver 17 for SQL Server. Update the server name if needed.

3. Run `ETL_Project.ipynb` to extract, clean and load the data. Run the table creation and insert cells once on a fresh database to avoid duplicate records.

4. Open the project folder in the terminal and run:

   ```bash
   py -m flask --app app run
   ```

5. Open http://127.0.0.1:5000 in your browser. An internet connection is needed to load Chart.js.

## Dashboard Screenshots

### Sales Dashboard

![Sales Dashboard](dashboard.png)

### Sales Details

![Sales Details](sales_details.png)
