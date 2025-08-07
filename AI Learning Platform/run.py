import streamlit as st

# ✅ Page config (must be FIRST)
st.set_page_config(page_title="AI Learning Platform", layout="wide")

# ✅ Then load modules and CSS
from pages import (
    dashboard,
    course_catalog,
    learning_paths,
    resource_library,
    discussion_forums,
    progress_tracker,
    settings_profile
)

# ✅ Load custom CSS for background
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style.css")  # 👈 Apply background and text styling

# ✅ Navigation options
PAGES = {
    "📊 Dashboard": dashboard,
    "📚 Course Catalog": course_catalog,
    "🧭 Learning Paths": learning_paths,
    "📂 Resource Library": resource_library,
    "💬 Discussion Forums": discussion_forums,
    "📈 Progress Tracker": progress_tracker,
    "⚙️ Settings & Profile": settings_profile
}

# ✅ Sidebar and page selector
st.sidebar.title("AI Learning Platform")
selection = st.sidebar.radio("Navigate", list(PAGES.keys()))

# ✅ Show selected page
page = PAGES[selection]
page.show()

# ✅ Footer / credits
st.sidebar.markdown("---")
st.sidebar.caption("👩‍💻 Created by Sreekari Manaswini")
