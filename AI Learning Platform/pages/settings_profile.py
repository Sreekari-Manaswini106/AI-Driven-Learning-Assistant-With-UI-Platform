import streamlit as st

def show():
    st.title("⚙️ Settings / Profile")
    st.write("Edit your name, preferences, and update your profile picture.")
    st.text_input("👤Full Name", "Sreekari")
    st.text_input("📧Email", "sreekari@example.com")
    st.selectbox("🔔 Notification Frequency", ["Daily", "Weekly", "Monthly"])
    st.selectbox("Theme", ["Light", "Dark", "System Default"])
    st.button("Save Changes")