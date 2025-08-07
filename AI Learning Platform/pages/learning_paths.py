import streamlit as st

def show():
    st.title("🧭 Learning Paths")
    st.markdown("""
    Create and manage personalized learning plans based on your goals.
    """)
    st.markdown("""
    **Beginner Path:**
    - AI Basics
    - Python Programming
    - Basic Projects

    **Advanced Path:**
    - Machine Learning
    - Deep Learning
    - Research Projects
    """)
    st.text_input("🎯 Goal (e.g., Become a Data Analyst)")
    st.checkbox("Intro to Python")
    st.checkbox("Data Analysis with Pandas")
    st.checkbox("Machine Learning Basics")