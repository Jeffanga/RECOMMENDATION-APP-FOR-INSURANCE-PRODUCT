import streamlit as st
import pandas as pd

# Load data
claims_df = pd.read_csv("claims_by_job_and_region.csv")
products_df = pd.read_csv("product_catalog.csv")

# Streamlit UI
st.title("Insurance Product Recommendation App")

st.markdown("""
Welcome to the Insurance Product Recommendation App.  
Please select your job and region to get personalized insurance product recommendations.  
You can also fill out the feedback form embedded below.
""")

# User input
job = st.selectbox("Select your Job", claims_df["Job"].unique())
region = st.selectbox("Select your Region", claims_df["Region"].unique())

# Filter claims data
filtered_claims = claims_df[(claims_df["Job"] == job) & (claims_df["Region"] == region)]

if not filtered_claims.empty:
    avg_claim = filtered_claims["Average_Claim_Amount"].values[0]
    claim_freq = filtered_claims["Claim_Frequency"].values[0]

    st.subheader("Claim Statistics")
    st.write(f"**Average Claim Amount:** ₦{avg_claim:,.2f}")
    st.write(f"**Claim Frequency:** {claim_freq} claims")

    # Recommendation logic
    st.subheader("Recommended Insurance Products")
    recommendations = []

    if avg_claim > 70000:
        recommendations.append("P001")  # Personal Accident Cover
    if claim_freq > 10:
        recommendations.append("P003")  # Health Micro Plan
    if job in ["POS Agent", "Driver"]:
        recommendations.append("P004")  # Device Protection Plan
    if job in ["Tailor", "Hairdresser"]:
        recommendations.append("P002")  # Fire & Burglary Insurance
    recommendations.append("P005")  # Life Starter Plan (default)

    recommended_products = products_df[products_df["Product_ID"].isin(recommendations)]
    st.dataframe(recommended_products[["Product_Name", "Monthly_Premium", "Benefits"]])
else:
    st.warning("No claim data available for the selected job and region.")

st.markdown("---")
st.markdown("For more details, kindly click on [www.axamansard.com](https://www.axamansard.com)")
