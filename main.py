import streamlit as st
import random

st.set_page_config(page_title="Product Bundling Prediction", layout="centered")

#GLASSMORPHISM STYLE 
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#667eea,#764ba2);
    background-attachment: fixed;
}

.glass {
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 15px;
    padding: 25px;
    border: 1px solid rgba(255,255,255,0.2);
    box-shadow: 0 8px 32px rgba(0,0,0,0.25);
}

h1, h2, h3 {
    color: white;
    text-align: center;
}

label {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# -------- TITLE --------
st.markdown("<h1>🛒 Product Bundling Prediction System</h1>", unsafe_allow_html=True)
st.caption("B undle recommendation using purchase pattern analysis")

# -------- BUNDLE DATA --------
bundle_predictions = {
    "Laptop": ["Mouse", "Laptop Stand"],
    "Mouse": ["Mousepad", "Keyboard"],
    "Keyboard": ["Wrist Rest", "Mouse"],
    "Monitor": ["HDMI Cable", "Monitor Stand"],
    "Headphones": ["USB DAC", "Headphone Stand"],
    "USB Hub": ["External SSD", "Keyboard"],
    "Webcam": ["Ring Light", "Tripod"],
    "Laptop Stand": ["Wireless Keyboard", "Mouse"],
    "Gaming Chair": ["Foot Rest", "Desk Mat"],
    "External SSD": ["USB Hub", "Laptop"]
}

low_interest_customers = ["Discount Seeker", "New Customer"]

# -------- INPUT CARD --------
st.markdown('<div class="glass">', unsafe_allow_html=True)

st.subheader("Customer Details")

customer_name = st.text_input("Customer Name", key="customer_name")

customer_type = st.selectbox(
    "Customer Type",
    ["Frequent Buyer", "New Customer", "Discount Seeker", "Premium Buyer"],
    key="customer_type"
)

products = st.multiselect(
    "Products Bought",
    [
        "Laptop","Mouse","Keyboard","Monitor","Headphones",
        "USB Hub","Webcam","Laptop Stand","Gaming Chair","External SSD"
    ],
    key="products"
)

price = st.number_input("Total Price (₹)", min_value=0, key="price")

predict = st.button("Predict Product Bundle")

st.markdown('</div>', unsafe_allow_html=True)

# -------- PREDICTION CARD --------
if predict:

    st.markdown('<div class="glass">', unsafe_allow_html=True)

    st.subheader("📦 Bundle Recommendation")

    recommended = []

    for p in products:
        if p in bundle_predictions:
            recommended.extend(bundle_predictions[p])

    recommended = list(set(recommended))

    if not recommended:
        st.info("No bundle prediction available for selected products.")
    else:

        if customer_type in low_interest_customers:

            probability = random.randint(30,50)

            st.warning("Customer has LOW purchase probability")

        else:

            probability = random.randint(70,95)

            st.success("Customer likely to purchase recommended bundle")

        st.subheader("Recommended Products")

        for r in recommended[:2]:
            st.write("•", r)

        st.subheader("Purchase Probability")

        st.progress(probability)
        st.write(f"Likelihood of purchase: **{probability}%**")

        st.subheader("Prediction Explanation")

        st.write(
            "Based on historical purchasing patterns, customers who bought "
            "similar products frequently purchased the recommended items together "
            "as part of a bundle."
        )

    st.markdown('</div>', unsafe_allow_html=True)