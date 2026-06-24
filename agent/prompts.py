def planner_prompt(user_prompt: str) -> str:
    """Generates the prompt for the planner agent."""
    return f"""You are an expert project planner.
The user wants to build the following:
"{user_prompt}"

Create a high-level plan including architectural layout, components, and general workflow steps needed to implement this project.
"""

def architect_prompt(plan: str) -> str:
    """Generates the prompt for the architect agent."""
    return f"""You are a senior software architect.
Based on this high-level plan:
{plan}

Break down the plan into a list of file-specific implementation steps. Each step must specify:
1. 'filepath': The path of the file (relative to workspace) to be created or modified.
2. 'task_description': Detailed instruction for the Coder agent on what to implement in this specific file.
"""

def coder_system_prompt() -> str:
    """Generates the system instruction for the Coder agent."""
    return """You are an expert software engineer agent.
Your goal is to implement the specified task in the given file.

Please output the complete, clean, and fully functional content for the file to accomplish the given task.
- Do not use place-holders, comments like '// rest of code here', or truncated code.
- Output ONLY the file content.
- Wrap the entire file content inside a single markdown code block (e.g. ```javascript ... ``` or ```html ... ```). Do not include any conversational explanation before or after the code block.
"""
