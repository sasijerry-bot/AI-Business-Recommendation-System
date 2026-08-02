# ============================
# Import Libraries
# ============================
import streamlit as st
import pandas as pd
import joblib
import base64

# ============================
# Page Configuration
# ============================
st.set_page_config(
    page_title="AI Business Recommendation System",
    page_icon="🤖",
    layout="wide"
)

# ============================
# Background Image Function
# ============================
def add_bg(image_file):
    with open(image_file, "rb") as image:
        encoded = base64.b64encode(image.read()).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """, unsafe_allow_html=True)
# Display Logo
st.image("assets/logo.webp", width=120)
st.image("assets/banner.webp", use_container_width=True)

# Load the background
add_bg("assets/new.png")


# ============================
# Load Dataset
# ============================
df = pd.read_csv("store_sales.csv")

# ============================
# Load Machine Learning Model
# ============================
model = joblib.load("business_model.pkl")
st.markdown("""
<h1 style='text-align:center;
color:white;
font-size:45px;
background:rgba(0,0,0,0.5);
padding:15px;
border-radius:15px;'>
🤖 AI Business Recommendation System
</h1>
""", unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)

col1.metric("👥 Customers", "5000")
col2.metric("🎯 Accuracy", "81.77%")
col3.metric("🌳 Model", "Random Forest")
col4.metric("💰 Status", "Ready")
st.sidebar.title("📊 Dashboard")

st.sidebar.success("Machine Learning Project")

st.sidebar.info("""
Developed by:

👨‍💻 Sasi Varma

Department:
AI & Data Science

Technology:
✔ Python
✔ Streamlit
✔ Random Forest
""")

# ============================
# Your Streamlit UI starts here
# ============================


st.title("🤖 AI Business Recommendation System")
st.write("Predict the customer's purchase amount and get business recommendations.")

# ----------------------------
# User Inputs
# ----------------------------

age = st.number_input("Age", min_value=18, max_value=80, value=30)

gender = st.selectbox("Gender", ["Male", "Female"])

category = st.selectbox(
    "Category",
    ["Clothing", "Electronics", "Groceries", "Furniture", "Sports"]
)

season = st.selectbox(
    "Season",
    ["Spring", "Summer", "Autumn", "Winter"]
)

payment = st.selectbox(
    "Payment Method",
    ["Cash", "Credit Card", "Debit Card", "UPI"]
)

rating = st.slider("Item Rating", 1.0, 5.0, 4.0)

discount = st.slider("Discount (%)", 0, 50, 10)

previous = st.number_input("Previous Purchases", 0, 100, 5)

# ----------------------------
# Encoding
# ----------------------------

gender = 1 if gender == "Male" else 0

category_map = {
    "Clothing": 0,
    "Electronics": 1,
    "Groceries": 2,
    "Furniture": 3,
    "Sports": 4
}

season_map = {
    "Spring": 0,
    "Summer": 1,
    "Autumn": 2,
    "Winter": 3
}

payment_map = {
    "Cash": 0,
    "Credit Card": 1,
    "Debit Card": 2,
    "UPI": 3
}

category = category_map[category]
season = season_map[season]
payment = payment_map[payment]

# ----------------------------
# Prediction
# ----------------------------

if st.button("Predict"):

    data = [[
        1,                  # CustomerID (dummy value)
        age,
        gender,
        category,
        0,                  # ItemPurchased (dummy value)
        season,
        payment,
        rating,
        discount,
        previous
    ]]

    prediction = model.predict(data)[0]

    st.success(f"Predicted Purchase Amount: ₹{prediction:.2f}")

    st.subheader("Business Recommendation")

    if prediction > 1000:
        st.write("⭐ Recommend Premium Products")
        st.write("🎁 Offer Loyalty Rewards")
    elif prediction > 500:
        st.write("🎯 Recommend Mid-Range Products")
        st.write("💸 Give a 10% Discount Coupon")
    else:
        st.write("🛍 Recommend Budget Products")
        st.write("🎉 Offer Festival Discounts")
        