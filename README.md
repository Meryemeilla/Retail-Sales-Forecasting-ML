# Retail-Sales-Forecasting-ML

## Overview
This project is a data science application designed to analyze historical retail inventory data and predict future sales (`Units Sold`). It combines exploratory data analysis, machine learning model training, and an interactive dashboard for business insights.

## Project Structure
- `Analysis.ipynb`: A comprehensive Jupyter notebook documenting the data cleaning, exploratory analysis, and model training process.
- `app.py`: A Streamlit-based web application providing a user interface for data visualization and sales forecasting.
- `model.pkl`: The serialized machine learning model used for predictions.

## Features
- **Key Business Metrics**: Total units sold, total revenue, average daily sales, and forecast error.
- **Sales Trend Analysis**: Daily sales evolution visualization.
- **Variable Importance**: Analysis showing that inventory level is the primary driver of sales.
- **Interactive Prediction**: Real-time sales forecasting based on user input.

## Installation & Usage
1. Clone the repository.
2. Install dependencies: `pip install streamlit pandas joblib matplotlib xgboost scikit-learn`.
3. Run the dashboard: `streamlit run app.py`.

## Modeling
The project evaluates several algorithms including Linear Regression, Random Forest, and XGBoost. The finding that inventory levels highly correlate with sales suggests that the model effectively captures supply-side constraints.
