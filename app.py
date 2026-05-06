import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="ICT in Renewable Energy", layout="wide")

# Title
st.title("ICT Role in Renewable Energy Dashboard")

# Sidebar
st.sidebar.header("Controls")

# File uploader (optional)
uploaded_file = st.sidebar.file_uploader("Upload your dataset (CSV)", type=["csv"])

# Load data
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("data/dataset.csv")
    except:
        st.warning("No dataset found. Please upload one.")
        st.stop()

# Show data
st.subheader("Dataset Preview")
st.dataframe(df)

# Basic info
st.subheader("Dataset Info")
st.write(df.describe())

# Column selection
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

if len(numeric_cols) > 0:
    col = st.selectbox("Select column for analysis", numeric_cols)

    # Plot
    st.subheader(f"Visualization of {col}")
    fig, ax = plt.subplots()
    df[col].plot(kind='line', ax=ax)
    st.pyplot(fig)

    # Mean value
    st.write(f"Average value of {col}: ", df[col].mean())

else:
    st.warning("No numeric columns found in dataset.")

# ICT-specific insight section (custom logic placeholder)
st.subheader("ICT Insights (Renewable Energy)")

if "energy_output" in df.columns and "sensor_efficiency" in df.columns:
    efficiency_score = df["energy_output"] * df["sensor_efficiency"]
    st.write("Computed ICT Efficiency Score:")
    st.line_chart(efficiency_score)
else:
    st.info("Add columns like 'energy_output' and 'sensor_efficiency' for ICT analysis.")

# Footer
st.write("Developed using Streamlit")
