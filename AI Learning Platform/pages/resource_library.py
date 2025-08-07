import streamlit as st

def show():
    st.title("📂 Resource Library")
    st.markdown("Browse articles, videos, and references.")
    st.markdown("""
    - 📄 [AI Fundamentals PDF](#)
    - 📊 [Kaggle Datasets](#)
    - 🎥 [Lecture Recordings](#)
    - 📚 [Research Papers](#)
    """)
    st.video("https://www.youtube.com/watch?v=rfscVS0vtbw")
    st.write("🔗 [Python Basics PDF](https://docs.python.org/3/tutorial/index.html)")
