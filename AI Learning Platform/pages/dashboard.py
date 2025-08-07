import streamlit as st

def show():
    st.title("📊 Dashboard")
    st.write("Overview of your learning progress, upcoming deadlines, and quick stats.")
    st.metric("Courses Enrolled", 4)
    st.metric("Completed Lessons", 22)
    st.metric("Time Spent This Week", "5 hrs")
