import streamlit as st
from pymongo import MongoClient
from datetime import datetime

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="💪",
    layout="centered"
)

# -------------------------
# MONGODB CONNECTION
# -------------------------
client = MongoClient(st.secrets["MONGO_URI_ST"])

db = client["bmi_database"]
collection = db["bmi_records"]

try:
    client.admin.command("ping")
    st.success("✅ MongoDB connected successfully!")
except Exception as e:
    st.error(f"❌ MongoDB connection failed: {e}")
    st.stop()

# -------------------------
# TITLE
# -------------------------
st.title("💪 BMI Calculator")
st.write("Enter your information to calculate your BMI.")

# -------------------------
# INPUTS
# -------------------------
name = st.text_input("Name")

height = st.number_input(
    "Height (cm)",
    min_value=50.0,
    max_value=250.0,
    value=180.0
)

weight = st.number_input(
    "Weight (kg)",
    min_value=20.0,
    max_value=300.0,
    value=80.0
)

# -------------------------
# CALCULATE
# -------------------------
if st.button("Calculate and Save"):

    if name.strip() == "":
        st.warning("Please enter your name.")

    else:
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        bmi = round(bmi, 2)

        # OUTPUT
        st.subheader("Results")

        st.write(f"**Name:** {name}")
        st.write(f"**Height:** {height} cm")
        st.write(f"**Weight:** {weight} kg")
        st.write(f"**BMI:** {bmi}")

        # SAVE TO MONGODB
        record = {
            "name": name,
            "height": height,
            "weight": weight,
            "bmi": bmi,
            "created_at": datetime.now()
        }

        collection.insert_one(record)

        st.success("✅ Data saved successfully to MongoDB!")