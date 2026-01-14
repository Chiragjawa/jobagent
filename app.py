import streamlit as st
from agent import run_agent

st.set_page_config("AI Job Agent", layout="wide")

st.title("🤖 Real Job Search Agent")
st.caption("Extracts actual openings from company portals")

category = st.selectbox("Job Type", ["Tech", "Non-Tech"])
employment = st.selectbox("Employment", ["Internship", "Full-Time"])
location = st.selectbox("Location", ["India", "Remote", "Bangalore"])
company = st.text_input("Company (optional)", placeholder="e.g. Swiggy")

if st.button("🔍 Find Jobs"):
    jobs = run_agent(category, employment, location, company)

    if not jobs:
        st.warning("No matching jobs found.")
    else:
        for j in jobs:
            st.markdown(
                f"""
                <div style="padding:12px;border-radius:8px;
                border:1px solid #1e293b;margin-bottom:10px">
                <b>🏢 {j['company']}</b><br>
                💼 {j['role']}<br>
                🌐 {j['portal']}<br>
                👉 <a href="{j['apply_link']}" target="_blank">Apply</a>
                </div>
                """,
                unsafe_allow_html=True
            )
