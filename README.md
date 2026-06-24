# GenAI Coder Buddy

GenAI Coder Buddy is an agentic software development assistant built using **LangGraph**, **LangChain**, and **Groq** (`llama-3.3-70b-versatile`). It uses a structured multi-agent pipeline to plan, design, and implement code files.

## Agent Architecture

The assistant executes tasks using a hierarchical StateGraph flow:
1. **Planner Agent**: Analyzes the user's prompt and generates a high-level architectural plan.
2. **Architect Agent**: Translates the high-level plan into a structured list of file-specific implementation steps (specifying target file paths and coding tasks).
3. **Coder Agent**: Executes each step sequentially, generating clean, functional code blocks and writing them directly to the workspace.

```mermaid
graph TD
    START --> Planner
    Planner --> Architect
    Architect --> Coder
    Coder --> |Next Step| Coder
    Coder --> |All Steps Done| END
```

---

## Features

* **Multi-Agent Pipeline**: Specialized agents for planning, architecture, and coding.
* **Direct File Writing**: Automatically creates files and folders inside the workspace.
* **Groq Integration**: High-speed generation using state-of-the-art models like Llama 3.3.
* **Live Progress Logging**: Real-time step tracking visible directly in the terminal interface.

---

## Requirements

* Python 3.11 or higher
* Active Groq API Key

---

## Getting Started

### 1. Set Up Environment
Create a `.env` file in the root directory (based on the provided template):
```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

### 2. Activate Virtual Environment
For Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Run the Buddy
Start the interactive multi-agent builder interface:
```powershell
python main.py
```
Enter your desired software details (e.g., *"Build a colourful modern todo app in html css and js"*), and the buddy will build it file-by-file.