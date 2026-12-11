import io
import streamlit as st
import seaborn as sns
import pandas as pd
import numpy as np

st.set_page_config(page_title="CSV Analytics Dashboard", page_icon="📊", layout="wide")

# sns.set_theme(style="whitegrid")

st.title("📊 CSV Data Analysis & Reporting")
st.write("Upload your CSV file to analyze and visualize the data.")

st.sidebar.header("Upload CSV File")
uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type=["csv"])

if uploaded_file is None:
    st.error("Please upload a CSV file to proceed.")
    st.write("You can upload a CSV file using the sidebar on the left. Once uploaded, the application will automatically analyze and visualize the data for you.")
    st.stop()
try:
    df = pd.read_csv(uploaded_file)
except Exception as e:
    st.error(f"Error reading the CSV file: {e}")
    st.stop()

if df.empty:
    st.error("The uploaded CSV file is empty. Please upload a valid CSV file with data.")
    st.stop()

tabs = st.tabs(["Preview", "Clean data", "Statistics", "Charts", "Export report"])

with tabs[0]:
    st.header("Data Preview")
    st.write("Here is a preview of the uploaded CSV data:")
    col1,col2,col3,col4 = st.columns(4)
    col1.metric("Number of Rows", df.shape[0])
    col2.metric("Number of Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())
    col4.metric("Duplicate Rows", df.duplicated().sum())
    st.dataframe(df.head(10))

    profile = pd.DataFrame({
        "Data type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum(),
        "Unique Values": df.nunique(),
        "Duplicate Rows": df.duplicated().sum()
    })

    with st.expander("Show Data Types", expanded=False):
        st.dataframe(profile)
    


with tabs[1]:
    st.header("Data Cleaning")
    st.write("This section allows you to clean the data by handling missing values and duplicates.")
    cleaned = df.copy()
    if st.checkbox("Remove duplicate rows"):
        cleaned = cleaned.drop_duplicates()
        st.success("Duplicate rows removed.")
        st.dataframe(cleaned)
    if st.checkbox("Handle missing values"):
        missing_cols = cleaned.columns[cleaned.isnull().any()].tolist()
        if missing_cols:
            for col in missing_cols:
                st.write(f"Columns with missing values: {col}")
                mode_value = cleaned[col].mode()[0]
                cleaned[col] = cleaned[col].fillna(mode_value)
                st.success(f"Missing values in column '{col}' filled with mode. '{mode_value}'")
                st.dataframe(cleaned)

with tabs[2]:
    st.header("Statistical Analysis")
    st.write("This section provides statistical insights into the data.")
    numeric = cleaned.select_dtypes(include=["number"]).columns.tolist()
    if numeric:
        st.write("Descriptive statistics for numeric columns:")
        st.dataframe(cleaned[numeric].describe().T)
    else:
        st.info("No numeric columns found in the dataset.")
    categorical = cleaned.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    if categorical:
        st.write("Descriptive statistics for categorical columns:")
        st.dataframe(cleaned[categorical].describe().T)
    else:
        st.info("No categorical columns found in the dataset.")

with tabs[3]:
    st.header("Data Visualization")
    st.write("This section allows you to create various charts and visualizations based on the data.")

with tabs[4]:
    st.header("Export Report")
    st.write("This section allows you to export the analysis report in various formats.")




            














