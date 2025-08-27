# Cafe Sales EDA Project

This repository contains the code and data for an Exploratory Data Analysis (EDA) project on cafe sales. The primary goal is to analyze sales data to uncover key insights and trends, providing a foundation for business decision-making.

## 📁 Project Structure

`cafe_sales_EDA.ipynb`: The main Jupyter Notebook where the EDA is performed. It includes data cleaning, analysis, and visualizations.

`dirty_cafe_sales.csv`: The raw dataset used for the analysis. It contains sales transaction data with missing values and inconsistencies.

`utilities.py`: A Python script containing reusable functions for data cleaning and visualization, designed to modularize the code and improve readability.

## ✨ Key Features

Data Cleaning and Preprocessing: The project addresses and handles various data quality issues, including:

- Missing values (NaN) across multiple columns.

- Inconsistent text values, such as "UNKNOWN" and "ERROR," which are treated as missing data.

- Incorrect data types, converting columns like 'Quantity', 'Price Per Unit', and 'Total Spent' from objects to appropriate numerical types.

- Exploratory Data Analysis (EDA): The notebook explores several aspects of the dataset to identify patterns and trends

- Time-based analysis of sales, including trends by month and day of the week.

- Identification of best-selling items by both quantity and total revenue.

- Analysis of sales distribution by payment method and customer location (in-store vs. takeaway).

- Data Visualization: The analysis is supported by various plots created with Matplotlib and Seaborn to provide a clear visual understanding of the data.

## 📈 Key Insights from EDA

The analysis yielded several valuable insights into the cafe's sales performance:

1. Top-Selling Items: The analysis identified the best-performing products, providing insights into customer preferences and potential for inventory optimization.

2. Sales Trends: The project reveals sales patterns over the year, highlighting peak seasons or months for business planning.

3. Customer Behavior: Insights into customer payment methods and preferred service locations (in-store or takeaway) offer opportunities for targeted marketing and service improvements.
