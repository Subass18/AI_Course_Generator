import streamlit as st
import requests
import os

# Backend URL - Smart detection based on environment
# In Docker: Use service name 'backend'
# Locally: Use localhost
def get_backend_url():
    """
    Determine backend URL based on environment.
    Priority:
    1. BACKEND_URL environment variable (if set)
    2. Auto-detect: localhost for local dev, backend for Docker
    """
    # Check if running in Docker (environment variable or file-based detection)
    in_docker = os.path.exists('/.dockerenv') or os.getenv('RUNNING_IN_DOCKER', 'false').lower() == 'true'
    
    # Get URL from env or use appropriate default
    if in_docker:
        return os.getenv("BACKEND_URL", "http://backend:8000")
    else:
        return os.getenv("BACKEND_URL", "http://localhost:8000")

BACKEND_URL = get_backend_url()

# Page configuration
st.set_page_config(
    page_title="AI Course Generator",
    page_icon="📚",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>

.main-title {
    font-size:40px;
    font-weight:700;
}

.subtitle {
    color:gray;
    font-size:18px;
}

div.stButton > button:first-child {
    background-color:#28a745;
    color:white;
    font-size:18px;
    height:3em;
    border-radius:8px;
    border:none;
}

div.stButton > button:hover {
    background-color:#1e7e34;
}

.card {
    background-color:#f9f9f9;
    padding:20px;
    border-radius:10px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-title">📚 AI Course Generator</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Generate a complete AI-powered learning roadmap in seconds.</p>', unsafe_allow_html=True)

st.markdown("---")

# Sidebar
with st.sidebar:

    st.header("⚙️ How It Works")

    st.markdown("""
    **Multi-Agent AI Workflow**

    1️⃣ Goal Analyzer  
    2️⃣ Prerequisite Agent  
    3️⃣ Resource Finder  
    4️⃣ Course Planner  
    5️⃣ Lesson Generator  
    """)

    st.markdown("---")

    st.info("💡 Example Prompt")
    st.code("Teach me Machine Learning in 30 days")

# Input Card
st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("🎯 What do you want to learn?")

prompt = st.text_input(
    "Enter your learning goal",
    value="Teach me Machine Learning in 30 days",
    placeholder="Example: Teach me Python programming in 30 days"
)

generate_button = st.button("Generate Course 🚀", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

# Generate Course
if generate_button and prompt:

    progress_bar = st.progress(0)

    with st.spinner("🤖 AI agents are generating your course..."):

        try:

            progress_bar.progress(10)

            response = requests.post(
                f"{BACKEND_URL}/generate-course",
                json={"prompt": prompt},
                timeout=120
            )

            progress_bar.progress(50)

            if response.status_code == 200:

                data = response.json()

                progress_bar.progress(100)

                st.success("✅ Course generated successfully!")

                # Debug raw API response
                with st.expander("🔍 View Raw API Response"):
                    st.json(data)

                # Handle nested or direct responses
                course_data = data.get("data", data)

                # DEBUG: show keys returned
                st.write("Returned keys:", list(course_data.keys()))

                tab1, tab2, tab3, tab4 = st.tabs([
                    "🎯 Goal",
                    "📋 Prerequisites",
                    "📚 Resources",
                    "📅 Course Plan"
                ])

                with tab1:
                    st.header("Learning Goal")
                    st.markdown(course_data.get("goal_analysis", "No goal analysis available"))

                with tab2:
                    st.header("Prerequisites")
                    st.markdown(course_data.get("prerequisites_list", "No prerequisites found"))

                with tab3:
                    st.header("Recommended Resources")
                    st.markdown(course_data.get("resources_list", "No resources available"))

                with tab4:
                    st.header("Course Roadmap")
                    st.markdown(course_data.get("roadmap_plan", "No roadmap generated"))

                    st.markdown("---")

                    st.header("Lessons")

                    lessons = course_data.get("lessons_content")

                    if lessons:
                        with st.expander("📖 View Detailed Lessons", expanded=False):
                            st.markdown(lessons)
                    else:
                        st.warning("No lessons generated")

            else:

                st.error(f"❌ API error: {response.status_code}")
                st.text(response.text)

        except requests.exceptions.Timeout:

            st.error("⏱️ Request timed out. Try again.")

        except requests.exceptions.ConnectionError:

            st.error("❌ Cannot connect to backend.")
            st.info(f"Expected backend URL: {BACKEND_URL}")

        except Exception as e:

            st.error(f"Unexpected error: {str(e)}")

elif generate_button and not prompt:

    st.warning("⚠️ Please enter a learning goal")

# Footer
st.markdown("---")

st.markdown("""
<div style='text-align:center;color:gray'>
AI Course Generator | LangGraph + FastAPI + Streamlit
</div>
""", unsafe_allow_html=True)