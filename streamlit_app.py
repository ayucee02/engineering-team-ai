
import sys
import io
import zipfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent
SRC_DIR = PROJECT_DIR / "src"

load_dotenv(PROJECT_DIR / ".env")
sys.path.insert(0, str(SRC_DIR))

import engineering_team.patch  # noqa: F401
from engineering_team.crew import EngineeringTeam
from engineering_team.tools.sandbox_tools import (
    reset_sandbox,
    SANDBOX_DIR,
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Engineering Team AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap'
    );

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .block-container {
        max-width: 1150px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -1.5px;
        line-height: 1.2;
        margin-bottom: 10px;
    }

    .hero-subtitle {
        color: #9CA3AF;
        font-size: 1.05rem;
        line-height: 1.6;
        margin-bottom: 25px;
    }

    .agent-card {
        padding: 18px;
        border: 1px solid rgba(128,128,128,0.22);
        border-radius: 14px;
        background: rgba(128,128,128,0.035);
        min-height: 130px;
    }

    .agent-card h3 {
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .agent-card p {
        color: #9CA3AF;
        font-size: 0.85rem;
        line-height: 1.5;
    }

    div[data-testid="stTextArea"] textarea {
        border-radius: 12px;
        font-size: 0.95rem;
    }

    div[data-testid="stButton"] button {
        border-radius: 10px;
        font-weight: 650;
        min-height: 44px;
    }

    div[data-testid="stDownloadButton"] button {
        border-radius: 10px;
        font-weight: 650;
        min-height: 44px;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128,128,128,0.2);
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## ⚙️ Engineering Team AI")
    st.caption("Your AI software development workspace")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🏗️ Build a project")
    st.markdown("📂 Generated projects")
    st.markdown("ℹ️ About")

    st.divider()

    st.markdown("### Your engineering team")

    st.markdown("👨‍💼 **Engineering Lead**")
    st.caption("Plans the system architecture")

    st.markdown("💻 **Backend Engineer**")
    st.caption("Develops application logic")

    st.markdown("🎨 **Frontend Engineer**")
    st.caption("Builds the user interface")

    st.markdown("🧪 **Test Engineer**")
    st.caption("Tests and validates the code")

    st.divider()

    st.markdown("### Technology")
    st.caption("CrewAI · Python · Gradio · Streamlit")

    st.divider()

    st.caption("Built as a multi-agent AI project")


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown(
    '<div class="hero-title">Build software with your AI team.</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero-subtitle">'
    'Turn your ideas into software using four specialized '
    'AI engineering agents. From architecture to testing.'
    '</div>',
    unsafe_allow_html=True,
)

st.divider()


# --------------------------------------------------
# AI AGENT OVERVIEW
# --------------------------------------------------

st.markdown("### Meet your AI engineering team")

col1, col2, col3, col4 = st.columns(4)

agents = [
    (
        "👨‍💼",
        "Engineering Lead",
        "Plans system architecture and defines the technical design."
    ),
    (
        "💻",
        "Backend Engineer",
        "Builds backend logic and application functionality."
    ),
    (
        "🎨",
        "Frontend Engineer",
        "Creates the Gradio interface and connects components."
    ),
    (
        "🧪",
        "Test Engineer",
        "Runs tests, identifies issues and validates the application."
    ),
]

for col, (emoji, name, description) in zip(
    [col1, col2, col3, col4], agents
):
    with col:
        st.markdown(
            f"""
            <div class="agent-card">
                <h3>{emoji} {name}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.divider()


# --------------------------------------------------
# PROJECT INPUT AND EXAMPLE PROMPTS
# --------------------------------------------------

st.markdown("### What would you like to build?")

st.caption(
    "Describe your application or choose an example to get started."
)

examples = {
    "📝 Task Manager": (
        "Build a task management application with user registration, "
        "login, task creation, deadlines, priorities, and progress tracking."
    ),

    "💰 Expense Tracker": (
        "Build a personal expense tracker with income and expense records, "
        "categories, monthly budgets, and dashboard analytics."
    ),

    "📚 Study Planner": (
        "Build a study planner with subjects, daily schedules, "
        "study goals, deadlines, and progress tracking."
    ),
}

if "requirements_input" not in st.session_state:
    st.session_state["requirements_input"] = ""

cols = st.columns(3)

for col, (label, prompt) in zip(cols, examples.items()):
    with col:
        if st.button(label, use_container_width=True):
            st.session_state["requirements_input"] = prompt

requirements = st.text_area(
    "Project requirements",
    key="requirements_input",
    placeholder=(
        "Example: Build a task management application with "
        "user accounts, task creation, deadlines, and progress tracking..."
    ),
    height=180,
)

st.caption(
    "Tip: Include the application's features, expected behavior "
    "and any specific requirements."
)

run_button = st.button(
    "🚀 Build my project",
    type="primary",
    use_container_width=True,
)


# --------------------------------------------------
# RUN CREWAI WORKFLOW
# --------------------------------------------------

if run_button:

    if not requirements.strip():

        st.warning("Please describe your project requirements first.")

    else:

        st.session_state["run_complete"] = False
        st.session_state.pop("crew_result", None)

        try:

            with st.spinner(
                "Your AI engineering team is working... "
                "This may take several minutes."
            ):

                reset_sandbox()

                result = EngineeringTeam().crew().kickoff(
                    inputs={"requirements": requirements}
                )

                st.session_state["crew_result"] = str(result)
                st.session_state["run_complete"] = True

            st.success(
                "Your Engineering Team has completed its workflow!"
            )

        except Exception as error:

            st.session_state["run_complete"] = False

            st.error("Something went wrong during execution.")

            with st.expander("View error details"):
                st.exception(error)


# --------------------------------------------------
# RESULTS DASHBOARD
# --------------------------------------------------

if st.session_state.get("run_complete", False):

    st.divider()

    st.markdown("## 🎉 Your project is ready")

    st.success(
        "Your AI engineering team has completed its workflow."
    )

    # Complete CrewAI output
    with st.expander("📋 View complete crew output"):

        st.write(
            st.session_state.get("crew_result", "")
        )

    # Collect generated files
    generated_files = []

    excluded = {
        ".venv",
        "__pycache__",
        ".git",
        ".pytest_cache",
    }

    if SANDBOX_DIR.exists():

        for path in SANDBOX_DIR.rglob("*"):

            if (
                path.is_file()
                and not any(part in excluded for part in path.parts)
            ):
                generated_files.append(path)

    # --------------------------------------------------
    # FILE CATEGORIZATION
    # --------------------------------------------------

    categories = {
        "Architecture": [],
        "Backend": [],
        "Frontend": [],
        "Testing": [],
        "Other": [],
    }

    for file_path in generated_files:

        name = file_path.name.lower()

        if name in ["design.md", "architecture.md"]:
            categories["Architecture"].append(file_path)

        elif name in [
            "models.py",
            "database.py",
            "backend.py",
        ]:
            categories["Backend"].append(file_path)

        elif name in [
            "app.py",
            "frontend.py",
            "ui.py",
        ]:
            categories["Frontend"].append(file_path)

        elif (
            "test" in name
            or "summary" in name
            or "report" in name
        ):
            categories["Testing"].append(file_path)

        else:
            categories["Other"].append(file_path)

    # --------------------------------------------------
    # DASHBOARD HEADER
    # --------------------------------------------------

    st.markdown("### 📁 Generated project files")

    st.caption(
        f"{len(generated_files)} files generated by your AI team."
    )

    # --------------------------------------------------
    # RESULTS TABS
    # --------------------------------------------------

    tab_arch, tab_back, tab_front, tab_test, tab_other = st.tabs([
        "🏗️ Architecture",
        "💻 Backend",
        "🎨 Frontend",
        "🧪 Testing",
        "📄 Other files",
    ])

    tab_mapping = [
        (tab_arch, "Architecture"),
        (tab_back, "Backend"),
        (tab_front, "Frontend"),
        (tab_test, "Testing"),
        (tab_other, "Other"),
    ]

    language_map = {
        ".py": "python",
        ".md": "markdown",
        ".json": "json",
        ".yaml": "yaml",
        ".yml": "yaml",
        ".toml": "toml",
        ".html": "html",
        ".css": "css",
        ".js": "javascript",
        ".txt": "text",
    }

    for tab, category in tab_mapping:

        with tab:

            files = sorted(categories[category])

            if not files:

                st.info("No files in this section yet.")

            for file_path in files:

                relative_path = file_path.relative_to(SANDBOX_DIR)

                with st.expander(
                    f"📄 {relative_path}",
                    expanded=True
                ):

                    try:

                        content = file_path.read_text(
                            encoding="utf-8"
                        )

                        language = language_map.get(
                            file_path.suffix.lower(),
                            "text"
                        )

                        st.code(
                            content,
                            language=language
                        )

                    except UnicodeDecodeError:

                        st.info(
                            "This file cannot be displayed as text."
                        )

    # --------------------------------------------------
    # DOWNLOAD GENERATED PROJECT
    # --------------------------------------------------

    st.divider()

    st.markdown("### Download your application")

    if generated_files:

        zip_buffer = io.BytesIO()

        with zipfile.ZipFile(
            zip_buffer,
            "w",
            zipfile.ZIP_DEFLATED
        ) as zip_file:

            for file_path in generated_files:

                relative_path = file_path.relative_to(SANDBOX_DIR)

                zip_file.write(
                    file_path,
                    arcname=str(relative_path)
                )

        st.download_button(
            label="⬇️ Download complete project (.zip)",
            data=zip_buffer.getvalue(),
            file_name="engineering_team_project.zip",
            mime="application/zip",
            use_container_width=True,
        )

    else:

        st.info("No generated files were found in the sandbox.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Engineering Team AI | Built with CrewAI, Python and Streamlit"
)
