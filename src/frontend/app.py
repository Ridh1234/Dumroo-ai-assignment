import os
import requests
import streamlit as st
from datetime import datetime, timezone

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Dumroo Admin AI", layout="wide")
st.title("Dumroo Admin AI Query Console")

with st.sidebar:
    st.header("Admin Login (Mock)")
    admin_id = st.text_input("Admin ID", value="admin01")
    name = st.text_input("Name", value="Alice Admin")
    grade = st.number_input("Grade scope", value=8, step=1)
    cls = st.text_input("Class scope", value="A")
    region = st.text_input("Region scope", value="East")
    st.markdown("Scopes restrict accessible data.")

if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_area("Ask a question", placeholder="Which students haven't submitted their homework yet?")

col1, col2 = st.columns([1,1])
with col1:
    run = st.button("Run Query", type="primary")
with col2:
    if st.button("Clear History"):
        st.session_state.history = []

if run and query.strip():
    payload = {
        "user": {
            "admin_id": admin_id,
            "name": name,
            "role": "admin",
            "scope": {"grade": grade, "class": cls, "region": region},
        },
        "query": query,
        "history": st.session_state.history,
    }
    try:
        resp = requests.post(f"{API_URL}/query", json=payload, timeout=30)
        if resp.status_code == 200:
            data = resp.json()
            st.session_state.history.append({"query": query, "response": data})
            st.success(data.get("summary"))
            st.dataframe(data.get("rows"))
        else:
            st.error(resp.text)
    except Exception as e:
        st.error(f"Error: {e}")

st.subheader("Conversation History")
for item in reversed(st.session_state.history[-10:]):
    with st.expander(item["query"], expanded=False):
        st.json(item["response"])

st.caption(f"Session started: {datetime.now(timezone.utc).isoformat()}")
