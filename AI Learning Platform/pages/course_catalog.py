import streamlit as st

def show():
    st.title("📚 Course Catalog")
    st.markdown("Explore available courses with detailed descriptions and reviews.")
    st.table({
        "Course Name": ["Intro to Python", "AI for Beginners", "Advanced Data Science"],
        "Duration": ["4 weeks", "6 weeks", "8 weeks"],
        "Rating": ["⭐⭐⭐⭐", "⭐⭐⭐⭐⭐", "⭐⭐⭐"]
    })
