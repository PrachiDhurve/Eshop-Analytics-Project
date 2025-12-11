# src/queries.py
from src.db import read_sql

def customers_revenue():
    q = """
    SELECT c.id as customer_id, c.name,
           SUM(oi.price * oi.quantity) AS revenue
    FROM customers c
    JOIN orders o ON c.id = o.customer_id
    JOIN order_items oi ON o.id = oi.order_id
    GROUP BY c.id, c.name
    ORDER BY revenue DESC;
    """
    return read_sql(q)

def product_performance():
    q = """
    SELECT p.id, p.name,
           COALESCE(SUM(oi.quantity),0) AS total_units,
           COALESCE(SUM(oi.price * oi.quantity),0) AS total_revenue
    FROM products p
    LEFT JOIN order_items oi ON p.id = oi.product_id
    GROUP BY p.id, p.name
    ORDER BY total_revenue DESC;
    """
    return read_sql(q)

def daily_revenue():
    q = """
    SELECT DATE(o.order_date) AS order_day,
           SUM(o.total_amount) AS daily_revenue,
           COUNT(*) AS total_orders
    FROM orders o
    GROUP BY DATE(o.order_date)
    ORDER BY order_day;
    """
    return read_sql(q)
