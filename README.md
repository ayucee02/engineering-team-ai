# ⚙️ Engineering Team AI

### An AI-powered software engineering team built with CrewAI

Engineering Team AI is a multi-agent system that transforms natural-language software requirements into structured application designs, backend implementations, frontend interfaces, and automated test suites.

Instead of relying on a single AI agent, the system coordinates four specialized AI engineers that collaborate through a sequential workflow to build and validate software.

[![Live Demo](https://img.shields.io/badge/Live-Demo-brightgreen?style=for-the-badge)](https://crewai-coursework-vpsssrvzly2tsappee3asms.streamlit.app/)

[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github)](https://github.com/ayucee02/engineering-team-ai)
---

## 🚀 Overview

Engineering Team AI simulates a collaborative software development team using specialized AI agents.

Users describe the application they want to build. The engineering team then:

- Analyses requirements and designs the system architecture.
- Implements backend functionality using Python.
- Creates a frontend interface using Gradio.
- Generates and executes unit tests to validate the backend.

The generated source files can be inspected and downloaded as a ZIP archive.

## 🧠 Multi-Agent Architecture

The system consists of four specialized agents working together through a sequential CrewAI workflow.

### 1. Engineering Lead
- Analyses high-level software requirements.
- Designs the system architecture.
- Defines modules, classes and function signatures.
- Delegates implementation tasks to the engineering team.

### 2. Backend Engineer
- Implements the backend architecture.
- Develops application logic and data models.
- Uses Python standard-library modules.
- Writes and manages generated source files.

### 3. Frontend Engineer
- Builds the user interface using Gradio.
- Connects frontend components to backend functionality.
- Validates that the interface constructs successfully.

### 4. Test Engineer
- Writes unit tests using Python's `unittest` framework.
- Executes tests against the backend implementation.
- Identifies defects and iterates on the implementation.
- Produces a test summary.

## 🏗️ System Workflow

```mermaid
flowchart TD
    A[User Requirements] --> B[Engineering Lead]
    B --> C[System Architecture]
    C --> D[Backend Engineer]
    C --> E[Frontend Engineer]
    C --> F[Test Engineer]
    D --> G[Backend Implementation]
    E --> H[Gradio Interface]
    F --> I[Unit Testing]
    G --> I
    I --> J[Generated Application]
    H --> J
    J --> K[Download Project]
```

## ✨ Features

- **Natural Language Input:** Describe software requirements without writing code.
- **Multi-Agent Collaboration:** Four specialized agents handle different engineering responsibilities.
- **Automated Architecture Design:** Generate structured technical designs.
- **Backend Code Generation:** Implement Python application logic.
- **Frontend Generation:** Create Gradio-based user interfaces.
- **Automated Testing:** Generate and execute unit tests.
- **Test Reporting:** Produce summaries of testing results.
- **Code Inspection:** View generated project files through the web interface.
- **Project Export:** Download generated source files as a ZIP archive.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| AI Agent Framework | CrewAI |
| LLM | Google Gemini |
| Programming Language | Python |
| Frontend Generation | Gradio |
| Web Interface | Streamlit |
| Testing | Python unittest |
| Package Management | uv |
| Execution Environment | Docker (local sandbox) |

## 📂 Project Structure

```text
crewai-coursework/
│
└── reference/
    └── engineering_team/
        │
        ├── streamlit_app.py
        ├── pyproject.toml
        ├── uv.lock
        │
        ├── src/
        │   └── engineering_team/
        │       ├── crew.py
        │       ├── main.py
        │       ├── patch.py
        │       ├── config/
        │       │   ├── agents.yaml
        │       │   └── tasks.yaml
        │       └── tools/
        │           └── sandbox_tools.py
        │
        └── sandbox/
            └── Generated project files
```

## ⚡ Getting Started

### Prerequisites

- Python 3.10–3.13
- uv package manager
- Docker
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/ayucee02/crewai-coursework.git

cd crewai-coursework/reference/engineering_team
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file inside `reference/engineering_team/`:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose API keys publicly.

### 4. Start Docker

Make sure Docker is running locally.

### 5. Launch the application

```bash
uv run streamlit run streamlit_app.py
```

Open the local URL displayed in your terminal.

## 🔮 Future Improvements

- Multi-provider LLM support with automatic fallback.
- Cloud-based isolated execution environments.
- Improved agent execution monitoring and status updates.
- Persistent project history.
- More advanced code validation and debugging.
- Support for additional programming languages and frameworks.

## 👩‍💻 Author

**Ayushi**

Third-year Undergraduate Student, Chemical Engineering  
Indian Institute of Technology Delhi

Interested in Artificial Intelligence, Multi-Agent Systems, Backend Engineering and AI-powered applications.

- GitHub: [@ayucee02](https://github.com/ayucee02)

---

*Built with CrewAI, Python, Gemini and Streamlit.*
