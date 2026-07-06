import streamlit as st
from pymongo import MongoClient

st.title("Sample MongoDB 😎")

uri = st.secrets["MONGO_URI_ST"]

client = MongoClient(uri)

try:
    client.admin.command("ping")
    st.success("DB connection done!")
except Exception as e:
    st.error("Gabim gjatë lidhjes me MongoDB")
    st.write(e)