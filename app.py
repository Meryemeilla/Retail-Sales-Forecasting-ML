# import streamlit as st
# import pandas as pd
# import joblib

# # Configuration page
# st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")

# st.title("Retail Sales Prediction App")

# # Charger données
# df = pd.read_csv("retail_store_inventory_data.csv")

# # Charger modèle
# model = joblib.load("model.pkl")

# st.subheader("Dataset Overview")
# st.dataframe(df.head())

# # Inputs utilisateur
# st.subheader("Sales Prediction")

# inventory = st.number_input("Inventory Level", min_value=0)
# price = st.number_input("Price", min_value=0.0)
# discount = st.slider("Discount (%)", 0, 100)
# competitor_price = st.number_input("Competitor Pricing", min_value=0.0)
# units_ordered = st.number_input("Units Ordered", min_value=0)
# holiday = st.selectbox("Holiday / Promotion", [0, 1])
# seasonality = st.selectbox(
#     "Seasonality",
#     ["Spring", "Summer", "Winter"]
# )



# if st.button("Predict Sales"):
#     input_data = pd.DataFrame({
#         "Inventory Level": [inventory],
#         "Price": [price],
#         "Discount": [discount],
#         "Competitor Pricing": [competitor_price],
#         "Units Ordered": [units_ordered],
#         "Holiday/Promotion": [holiday],

#         "Seasonality_Spring": [1 if seasonality == "Spring" else 0],
#         "Seasonality_Summer": [1 if seasonality == "Summer" else 0],
#         "Seasonality_Winter": [1 if seasonality == "Winter" else 0],
#     })

    
#     input_data = input_data[model.feature_names_in_]

#     prediction = model.predict(input_data)

#     st.success(f"Predicted Units Sold: {prediction[0]:.2f}")
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# -------------------------
# CONFIGURATION
# -------------------------
st.set_page_config(page_title="Retail Analytics Dashboard", layout="wide")

st.title("Retail Analytics & Sales Prediction Dashboard")

# -------------------------
# LOAD DATA
# -------------------------
df = pd.read_csv("retail_store_inventory_data.csv")


if "Revenue" not in df.columns:
    df["Revenue"] = df["Units Sold"] * df["Price"] * (1 - df["Discount"]/100)

if "Forecast Error" not in df.columns:
    df["Forecast Error"] = df["Demand Forecast"] - df["Units Sold"]
    
model = joblib.load("model.pkl")

# -------------------------
# KPIs (GLOBAL METRICS)
# -------------------------
total_sales = df["Units Sold"].sum()
total_revenue = df["Revenue"].sum()
avg_sales = df["Units Sold"].mean()
avg_forecast_error = df["Forecast Error"].mean()

st.subheader("Key Business Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Units Sold", f"{total_sales:,.0f}")
col2.metric("Total Revenue", f"{total_revenue:,.0f}")
col3.metric("Average Daily Sales", f"{avg_sales:,.1f}")
col4.metric("Avg Forecast Error", f"{avg_forecast_error:,.2f}")

st.divider()

# -------------------------
# TABS
# -------------------------
tab1, tab2, tab3 = st.tabs(["Overview", "Data Analysis", "Prediction"])

# =====================================================
# TAB 1 — OVERVIEW
# =====================================================
with tab1:

    st.subheader("Dataset Snapshot")
    st.dataframe(df.head())

    st.subheader("Sales Trend")

    daily_sales = df.groupby("Date")["Units Sold"].sum()

    fig, ax = plt.subplots()
    ax.plot(daily_sales)
    ax.set_title("Daily Sales Evolution")
    ax.set_xlabel("Date")
    ax.set_ylabel("Units Sold")

    st.pyplot(fig)

# =====================================================
# TAB 2 — DATA ANALYSIS
# =====================================================
with tab2:

    st.subheader("Discount vs Sales")

    fig, ax = plt.subplots()
    ax.scatter(df["Discount"], df["Units Sold"])
    ax.set_xlabel("Discount")
    ax.set_ylabel("Units Sold")

    st.pyplot(fig)

    st.subheader("Forecast Error Distribution")

    fig, ax = plt.subplots()
    ax.hist(df["Forecast Error"], bins=30)
    ax.set_xlabel("Forecast Error")

    st.pyplot(fig)

    st.subheader("Sales by Seasonality")

    season_sales = df.groupby("Seasonality")["Units Sold"].mean()

    fig, ax = plt.subplots()
    ax.bar(season_sales.index, season_sales.values)

    st.pyplot(fig)

# =====================================================
# TAB 3 — PREDICTION
# =====================================================
with tab3:

    st.subheader("Sales Prediction")

    col1, col2 = st.columns(2)

    with col1:
        inventory = st.number_input("Inventory Level", min_value=0)
        units_ordered = st.number_input("Units Ordered", min_value=0)
        price = st.number_input("Price", min_value=0.0)

    with col2:
        discount = st.slider("Discount (%)", 0, 100)
        competitor_price = st.number_input("Competitor Pricing", min_value=0.0)
        holiday = st.selectbox("Holiday / Promotion", [0, 1])
        seasonality = st.selectbox("Seasonality", ["Spring", "Summer", "Winter"])

    if st.button("Predict"):

        input_data = pd.DataFrame({
            "Inventory Level": [inventory],
            "Units Ordered": [units_ordered],
            "Price": [price],
            "Discount": [discount],
            "Holiday/Promotion": [holiday],
            "Competitor Pricing": [competitor_price],

            "Seasonality_Spring": [1 if seasonality == "Spring" else 0],
            "Seasonality_Summer": [1 if seasonality == "Summer" else 0],
            "Seasonality_Winter": [1 if seasonality == "Winter" else 0],
        })

        # FIX ROBUSTE
        input_data = input_data[model.feature_names_in_]

        prediction = model.predict(input_data)[0]

        st.metric("Predicted Units Sold", f"{prediction:.0f}")

        revenue = prediction * price * (1 - discount / 100)
        st.metric("Estimated Revenue", f"{revenue:,.2f}")