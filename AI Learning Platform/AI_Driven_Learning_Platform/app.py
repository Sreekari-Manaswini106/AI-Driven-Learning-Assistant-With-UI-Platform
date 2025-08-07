from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import requests
import pandas as pd
import io
import datetime

def main():
    
    st.title("🎓 AI-Driven Learning Assistant")

    # 👤 Your name under the title
    st.markdown("<h4 style='text-align: center; color: gray;'>by Sreekari Manaswini</h4>", unsafe_allow_html=True)

    # Sidebar navigation
    page = st.sidebar.radio("📌 Choose a section:", ["🤖 AI Chat Assistant", "📥 Student Quiz Uploader"])

    # Section 1: AI Assistant
    if page == "🤖 AI Chat Assistant":
        st.header("💬 Ask Me Anything - AI Assistant")
        user_input = st.text_input("🔍 Enter your question:")
        
        if st.button("Get Answer"):
            if user_input:
                try:
                    response = requests.post("http://localhost:9999/ask", json={"query": user_input})
                    if response.status_code == 200:
                        result = response.json()
                        st.success("✅ Answer:")
                        st.write(result.get("response", "❌ No response received."))
                    else:
                        st.error("❌ Error fetching response from backend.")
                except Exception as e:
                    st.error(f"❌ Exception: {e}")
            else:
                st.warning("⚠️ Please enter a question.")

    # Section 2: Quiz File Upload
    elif page == "📥 Student Quiz Uploader":
        st.header("📄 Upload Student Quiz File (CSV)")
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                st.success("✅ File successfully uploaded!")
                st.dataframe(df)

                if st.button("📤 Send to FastAPI"):
                    try:
                        content = uploaded_file.getvalue().decode("utf-8")
                        response = requests.post("http://localhost:9999/upload-quiz", files={"file": ("quiz.csv", content)})
                        if response.status_code == 200:
                            result = response.json()
                            st.success("✅ Quiz uploaded successfully!")
                            st.write(result)
                        else:
                            st.error("❌ Upload failed. Server error.")
                    except Exception as e:
                        st.error(f"❌ Exception while uploading: {e}")
            except Exception as e:
                st.error(f"❌ Failed to read file: {e}")

    # Footer
    st.markdown("---")
    st.markdown(
        f"<p style='text-align: center; font-size: 12px;'>© {datetime.datetime.now().year} AI-Driven Learning Platform</p>",
        unsafe_allow_html=True
    )

# Allow both standalone and import use
if __name__ == "__main__":
    main()
