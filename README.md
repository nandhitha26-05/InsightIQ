# InsightIQ - Sales Analytics Dashboard

An end-to-end sales analytics project that cleans, analyzes, and visualizes retail sales data using Python, MySQL, and Streamlit.

## Features
- Data cleaning and preprocessing with Pandas
- Sales data stored and queried via MySQL
- Interactive dashboard built with Streamlit
- Key metrics: Sum of Sales, Sum of Profit
- Top 10 Customers by Sales
- Category-wise product sales analysis

## Tech Stack
- Python (Pandas)
- MySQL
- Streamlit

## Project Structure
InsightIQ/
├── src/
│   ├── data_loader.py
│   ├── eda.py
│   ├── mysql_connection.py
│   └── visualization.py
├── streamlit_app/
│   └── app.py
├── data/cleaned/
└── outputs/

## How to Run
pip install -r requirements.txt
streamlit run streamlit_app/app.py

## Status
Core dashboard complete. Power BI integration coming soon.

## Author
Nanditha Reddy