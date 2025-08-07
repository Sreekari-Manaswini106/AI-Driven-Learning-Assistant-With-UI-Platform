import streamlit as st
import pandas as pd
import altair as alt

def show():
    st.title("📈 Progress Tracker")
    st.write("Visual analytics on your learning journey.")
    data = pd.DataFrame({
        "Week": ["Week 1", "Week 2", "Week 3", "Week 4"],
        "Hours": [3, 5, 4, 6]
    })
    chart = alt.Chart(data).mark_bar().encode(x='Week', y='Hours')
    st.altair_chart(chart, use_container_width=True)