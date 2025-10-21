import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
# shipment_tracker.py
import streamlit as st
import pandas as pd
import os

# Set page config
st.set_page_config(page_title="Shipment Tracker", layout="wide")

# Load existing data or create new DataFrame
DATA_FILE = "shipments.csv"

if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=["Shipment Number", "Carrier", "Tracking Number", "Shipment Status", "Claim Initiated", "Notes"])

# --- Sidebar: Add New Shipment ---
st.sidebar.header("Add New Shipment")

with st.sidebar.form("shipment_form", clear_on_submit=True):
    shipment_number = st.text_input("Shipment Number")
    carrier = st.selectbox("Carrier", ["UPS", "FedEx", "Echo", "Nolan"])
    tracking_number = st.text_input("Tracking Number")
    status = st.selectbox("Shipment Status", ["Label Created", "In Transit", "Delivered", "Exception", "Unknown"])
    claim = st.selectbox("Claim Initiated?", ["No", "Yes"])
    notes = st.text_area("Notes (optional)")
    submitted = st.form_submit_button("Add Shipment")

    if submitted:
        if shipment_number and tracking_number:
            new_row = {
                "Shipment Number": shipment_number,
                "Carrier": carrier,
                "Tracking Number": tracking_number,
                "Shipment Status": status,
                "Claim Initiated": claim,
                "Notes": notes
            }
            df = df.append(new_row, ignore_index=True)
            df.to_csv(DATA_FILE, index=False)
            st.success("Shipment added!")
        else:
            st.warning("Shipment Number and Tracking Number are required.")

# --- Main: Display Table ---
st.title("📦 Shipment Tracking Dashboard")

# Filter by carrier or status
col1, col2 = st.columns(2)
with col1:
    filter_carrier = st.multiselect("Filter by Carrier", options=df["Carrier"].unique(), default=df["Carrier"].unique())
with col2:
    filter_status = st.multiselect("Filter by Status", options=df["Shipment Status"].unique(), default=df["Shipment Status"].unique())

filtered_df = df[
    (df["Carrier"].isin(filter_carrier)) &
    (df["Shipment Status"].isin(filter_status))
]

st.dataframe(filtered_df, use_container_width=True)

# --- Optional: Download ---
st.download_button("📥 Download CSV", data=filtered_df.to_csv(index=False), file_name="filtered_shipments.csv", mime="text/csv")
