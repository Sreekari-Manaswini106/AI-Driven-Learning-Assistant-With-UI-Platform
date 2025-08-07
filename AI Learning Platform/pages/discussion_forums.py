import streamlit as st

def show():
    st.title("💬 Discussion Forums")
    st.markdown("Ask questions, share knowledge, and connect with peers.")
    st.text_area("💬 Start a new discussion",placeholder="Ask your question or share something useful...")
    st.button("Post")