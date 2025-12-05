import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from PyPDF2 import PdfReader
load_dotenv()
st.set_page_config(page_title="Data Analyst AI", page_icon="📊")
st.title("📊 Data Analyst AI Agent")
st.write("Build By Gotam Sai Varshith")
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    api_key = st.sidebar.text_input("Enter Google API Key", type="password")
if not api_key:
    st.warning("⚠️ Please enter your Google API Key to proceed.")
    st.stop()
uploaded_file = st.file_uploader("Choose a file", type=["csv", "pdf"])
if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        st.success("✅ CSV File Uploaded!")
        df = pd.read_csv(uploaded_file)
        st.write("### Preview of Data:")
        st.dataframe(df.head())
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
            google_api_key=api_key
        )
        agent = create_pandas_dataframe_agent(
            llm,
            df,
            verbose=True,
            allow_dangerous_code=True
        )
        user_question = st.text_input("Ask a question about your CSV:")
        if user_question:
            with st.spinner("Thinking... 🤔"):
                try:
                    response = agent.invoke(user_question)
                    st.write("### 🤖 Answer:")
                    if isinstance(response, dict) and 'output' in response:
                        st.write(response['output'])
                    else:
                        st.write(response)
                except Exception as e:
                    st.error(f"Error: {e}")
else:
    st.info("👆 Please upload a CSV to start.")
