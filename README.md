📌 Eshop Analytics – SQL + Python + Streamlit Project

This project is a simple end-to-end analytics pipeline built using PostgreSQL, Python, Pandas, and Streamlit.
It analyzes sales, customers, orders, and product performance for a mock e-commerce store.

🔧 Tech Used
PostgreSQL
SQLAlchemy + Pandas
Matplotlib / Plotly
Streamlit
Python (WSL Ubuntu)

📊 Features
Top products by revenue
Top customers by revenue
Daily revenue trend
KPI metrics
Expandable raw data tables
Clean project structure with modular SQL queries

🗂 Project Structure
src/
 ├─ db.py            # database connection
 ├─ queries.py       # reusable SQL queries
 ├─ visuals.py       # chart helpers
 └─ app.py           # Streamlit dashboard
.env                 # DB credentials (ignored in git)
requirements.txt

▶️ How to Run
pip install -r requirements.txt
streamlit run src/app.py

⭐ Why This Project?

A lightweight but complete pipeline that demonstrates:
SQL joins & aggregations
Python ↔ PostgreSQL connectivity
Interactive dashboard building
