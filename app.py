
from flask import Flask, render_template
import pyodbc

app = Flask(__name__)

@app.route("/")
def home():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=SalesDB;"
        "Trusted_Connection=yes;"
    )

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Sales")
    sales = cursor.fetchall()

    cursor.execute("""
        SELECT SUM(total_amount), COUNT(*),
        COUNT(DISTINCT customer)
        FROM Sales
    """)
    summary = cursor.fetchone()

    cursor.execute("""
        SELECT product, SUM(total_amount)
        FROM Sales
        GROUP BY product
    """)
    products = cursor.fetchall()

    product_names = [row[0] for row in products]
    product_sales = [float(row[1]) for row in products]

    cursor.execute("""
        SELECT customer, SUM(total_amount)
        FROM Sales
        GROUP BY customer
    """)
    customers = cursor.fetchall()

    customer_names = [row[0] for row in customers]
    customer_sales = [float(row[1]) for row in customers]

    conn.close()

    return render_template(
        "index.html",
        sales=sales,
        summary=summary,
        product_names=product_names,
        product_sales=product_sales,
        customer_names=customer_names,
        customer_sales=customer_sales
    )
app.run()
