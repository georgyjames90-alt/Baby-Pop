import streamlit as st

# Core Business Logic
st.set_page_config(page_title="Vitality Ledger", page_icon="⚡")
st.title("⚡ Vitality Ledger Pro")

# Tracking System
water = st.slider("Water (L)", 0.0, 5.0, 2.5)
sleep = st.slider("Sleep (H)", 0, 12, 7)
score = int((water/5 * 50) + (sleep/12 * 50))

st.metric("Vitality Score", f"{score}/100")

# Monetization Link
st.divider()
st.write("### 💎 Unlock Centennial Longevity Plan")
st.link_button("Upgrade to Pro - $9.99/mo", "https://buy.stripe.com/test_demo") 

# Requirements for the server
with open("requirements.txt", "w") as f:
    f.write("streamlit")
