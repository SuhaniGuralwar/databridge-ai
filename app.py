import streamlit as st
import pandas as pd
from db_engine import init_mock_db, run_query
from rag_sql import get_sql_chain

st.set_page_config(page_title="DataBridge AI", page_icon="📊", layout="wide")

init_mock_db()

st.title("📊 DataBridge AI")
st.caption("Natural Language Interface for Enterprise Databases")

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("OpenAI API Key", type="password")
    st.markdown("---")
    st.markdown("### 🗄️ Sample Database")
    if st.checkbox("View Customers Table"):
        st.dataframe(run_query("SELECT * FROM customers"))
    if st.checkbox("View Orders Table"):
        st.dataframe(run_query("SELECT * FROM orders"))

# Chat Execution Interface
st.subheader("💬 Ask Your Database")
question = st.text_input(
    "Enter a question in plain English:", 
    placeholder="e.g., Show top customers by total order amount in North America"
)

if st.button("Generate & Run Query"):
    if not api_key:
        st.error("Please enter your OpenAI API Key in the sidebar.")
    elif not question:
        st.warning("Please type a question.")
    else:
        try:
            with st.spinner("Analyzing database schema and executing SQL..."):
                agent = get_sql_chain(api_key)
                response = agent.invoke({"input": question})
                
                st.success("Query Executed Successfully!")
                st.markdown("### 🤖 AI Agent Response:")
                st.write(response["output"])
                
        except Exception as e:
            st.error(f"Error processing request: {e}")