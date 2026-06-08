"""
AI Workflow Triage Assistant

How to run:
1. Install requirements:
   pip install -r requirements.txt

2. Start the app:
   streamlit run app.py

3. Upload data/sample_requests.csv
4. Click the download button to save the triaged output.
"""

import csv
from io import StringIO

import pandas as pd
import streamlit as st

from triage_logic import triage_request


st.set_page_config(
    page_title="AI Workflow Triage Assistant",
    page_icon="✅",
    layout="wide"
)

st.title("AI Workflow Triage Assistant")
st.write(
    "Upload a CSV of incoming requests. The app will categorize each request, "
    "suggest urgency, assign a suggested owner, recommend a next step, and draft a response."
)

st.info(
    "Portfolio note: This project uses fictional sample data and simple rule-based logic. "
    "It demonstrates workflow thinking, automation design, and AI-assisted development."
)

uploaded_file = st.file_uploader("Upload request CSV", type=["csv"])

if uploaded_file is None:
    st.write("Start by uploading `data/sample_requests.csv` from this project.")
    st.stop()

try:
    df = pd.read_csv(uploaded_file)
except Exception as error:
    st.error(f"Could not read the uploaded file. Error: {error}")
    st.stop()

required_columns = {"request_id", "date_received", "message", "requester_type"}
missing_columns = required_columns - set(df.columns)

if missing_columns:
    st.error(f"Your CSV is missing these required columns: {', '.join(missing_columns)}")
    st.stop()

triaged_rows = []
for _, row in df.iterrows():
    triaged_rows.append(triage_request(row.to_dict()))

output_df = pd.DataFrame(triaged_rows)

st.subheader("Triaged Requests")
st.dataframe(output_df, use_container_width=True)

st.subheader("Quick Summary")

col1, col2, col3 = st.columns(3)
col1.metric("Total Requests", len(output_df))
col2.metric("High Urgency", int((output_df["urgency"] == "High").sum()))
col3.metric("Needs Review", int((output_df["status"] == "Needs Review").sum()))

st.subheader("Requests by Category")
category_counts = output_df["category"].value_counts()
st.bar_chart(category_counts)

csv_buffer = StringIO()
output_df.to_csv(csv_buffer, index=False)

st.download_button(
    label="Download triaged CSV",
    data=csv_buffer.getvalue(),
    file_name="triaged_requests_output.csv",
    mime="text/csv"
)
