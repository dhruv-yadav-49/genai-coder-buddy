import os
from dotenv import load_dotenv
from langchain_core.globals import set_verbose, set_debug
from langchain_groq import ChatGroq
from langgraph.constants import END
from langgraph.graph import StateGraph
from langgraph.prebuilt import create_react_agent

from agent.prompts import planner_prompt, architect_prompt, coder_system_prompt
from agent.states import Plan, TaskPlan, CoderState
from agent.tools import write_file, read_file, get_current_directory, list_files

# Load environment variables
_ = load_dotenv()

# Enable LangChain verbose/debug logging
set_debug(True)
set_verbose(True)

# Initialize the Groq LLM using the configured model from .env or fallback to llama-3.3-70b-versatile
model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model=model_name,
    groq_api_key=api_key,
    temperature=0.2
)

def planner_agent(state: dict) -> dict:
    """Converts user prompt into a structured Plan."""
    user_prompt = state["user_prompt"]
    resp = llm.with_structured_output(Plan).invoke(
        planner_prompt(user_prompt)
    )
    if resp is None:
        raise ValueError("Planner did not return a valid response.")
    return {"plan": resp}

def architect_agent(state: dict) -> dict:
    """Creates TaskPlan from Plan."""
    plan: Plan = state["plan"]
    resp = llm.with_structured_output(TaskPlan).invoke(
        architect_prompt(plan=plan.model_dump_json())
    )
    if resp is None:
        raise ValueError("Architect did not return a valid response.")

    resp.plan = plan
    print(resp.model_dump_json())
    return {"task_plan": resp}

def coder_agent(state: dict) -> dict:
    """LangGraph coder agent that generates and saves files directly."""
    coder_state: CoderState = state.get("coder_state")
    if coder_state is None:
        coder_state = CoderState(task_plan=state["task_plan"], current_step_idx=0)

    steps = coder_state.task_plan.implementation_steps
    if coder_state.current_step_idx >= len(steps):
        return {"coder_state": coder_state, "status": "DONE"}

    current_task = steps[coder_state.current_step_idx]
    
    # Safely retrieve existing content if file exists
    try:
        existing_content = read_file.invoke({"path": current_task.filepath})
    except Exception:
        existing_content = ""

    system_prompt = coder_system_prompt()
    user_prompt = (
        f"Task: {current_task.task_description}\n"
        f"File: {current_task.filepath}\n"
        f"Existing content:\n{existing_content}\n"
    )

    # Invoke LLM directly to obtain new file content
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
    
    # Call the LLM
    response = llm.invoke(messages)
    content = response.content
    
    # Parse the markdown code block from the response
    import re
    # Match ```optional_lang_name\n(content)```
    match = re.search(r"```(?:\w+)?\n(.*?)\n```", content, re.DOTALL)
    if match:
        parsed_code = match.group(1)
    else:
        parsed_code = content.strip()
        
    # Directly write content to the file
    try:
        write_file.invoke({"path": current_task.filepath, "content": parsed_code})
    except Exception as e:
        print(f"Error writing file {current_task.filepath}: {e}")

    coder_state.current_step_idx += 1
    return {"coder_state": coder_state}

# Define the StateGraph structure
graph = StateGraph(dict)

graph.add_node("planner", planner_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)

graph.add_edge("planner", "architect")
graph.add_edge("architect", "coder")
graph.add_conditional_edges(
    "coder",
    lambda s: "END" if s.get("status") == "DONE" else "coder",
    {"END": END, "coder": "coder"}
)

graph.set_entry_point("planner")
agent = graph.compile()

if __name__ == "__main__":
    result = agent.invoke(
        {"user_prompt": "Build a colourful modern todo app in html css and js"},
        {"recursion_limit": 100}
    )
    print("Final State:", result)
