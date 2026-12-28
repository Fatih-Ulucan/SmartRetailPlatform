import os 
import pandas as pd 
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

url = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password=os.environ["DB_PASSWORD"],
    host="localhost",
    port="5432",
    database="smart_retail_db"
)
engine = create_engine(url)
query ="""
SELECT 
    fs.fact_id,
    dd.full_date,
    dc.name AS customer,
    dp.name AS product,
    fs.quantity,
    fs.total_amount
FROM fact_sales fs 
JOIN dim_date dd ON fs.date_id= dd.date_id
JOIN dim_customer dc ON fs.customer_id= dc.customer_id
JOIN dim_product dp ON dp.product_id= fs.product_id
ORDER BY dd.full_date
"""

df = pd.read_sql(query, engine)

print(df.head())
print("\nRows, columns:", df.shape)
print("Distinc customers:", df["customer"].nunique())