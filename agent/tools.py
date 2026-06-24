import os
import subprocess
from langchain_core.tools import tool

@tool
def read_file(path: str) -> str:
    """Read the contents of a file at the specified absolute or relative path."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

@tool
def write_file(path: str, content: str) -> str:
    """Write or overwrite the contents of a file at the specified path."""
    try:
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote to {path}"
    except Exception as e:
        return f"Error writing file: {e}"

@tool
def list_directory(path: str = ".") -> str:
    """List all files and folders in the specified directory path."""
    try:
        items = os.listdir(path)
        return "\n".join(items) if items else "Directory is empty."
    except Exception as e:
        return f"Error listing directory: {e}"

@tool
def list_files(path: str = ".") -> str:
    """List files in the specified directory path."""
    try:
        items = os.listdir(path)
        return "\n".join(items) if items else "Directory is empty."
    except Exception as e:
        return f"Error listing directory: {e}"

@tool
def get_current_directory() -> str:
    """Get the current working directory path."""
    return os.getcwd()

@tool
def run_command(command: str) -> str:
    """Run a terminal command in the workspace directory and return the output."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        output = f"Exit code: {result.returncode}\n"
        if result.stdout:
            output += f"Stdout:\n{result.stdout}\n"
        if result.stderr:
            output += f"Stderr:\n{result.stderr}\n"
        return output
    except subprocess.TimeoutExpired:
        return "Command timed out after 30 seconds."
    except Exception as e:
        return f"Error running command: {e}"

tools_list = [read_file, write_file, list_directory, list_files, get_current_directory, run_command]
