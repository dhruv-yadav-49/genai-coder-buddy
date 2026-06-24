import sys
from dotenv import load_dotenv
from agent.graph import agent

# Load environment variables
load_dotenv()

def main():
    print("================================================")
    print("      Welcome to GenAI Coder Buddy!             ")
    print("================================================")
    print("Initializing LangGraph multi-agent pipeline...")
    
    try:
        pipeline = agent
        print("Pipeline initialized successfully!")
    except Exception as e:
        print(f"Failed to initialize pipeline: {e}", file=sys.stderr)
        print("Please check your .env configuration.", file=sys.stderr)
        return

    print("\nEnter the application or tool you want to build.")
    print("E.g., 'Build a colourful modern todo app in html css and js'")
    
    try:
        user_prompt = input("\nYour prompt > ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting. Goodbye!")
        return
        
    if not user_prompt:
        print("Empty prompt. Exiting.")
        return
        
    print("\nStarting multi-agent execution. Please wait...")
    
    try:
        # Run the graph and stream events
        for event in pipeline.stream({"user_prompt": user_prompt}, {"recursion_limit": 100}):
            for node_name, state_update in event.items():
                print(f"\n--- [Node: {node_name}] ---")
                if node_name == "planner":
                    plan = state_update.get("plan")
                    if plan:
                        print("High-Level Plan:")
                        print(f"Overview: {plan.overview}")
                        print("Steps:")
                        for step in plan.steps:
                            print(f"- {step}")
                elif node_name == "architect":
                    task_plan = state_update.get("task_plan")
                    if task_plan:
                        print("Detailed Implementation Steps:")
                        for idx, step in enumerate(task_plan.implementation_steps, 1):
                            print(f"{idx}. File: {step.filepath}")
                            print(f"   Task: {step.task_description}")
                elif node_name == "coder":
                    coder_state = state_update.get("coder_state")
                    if coder_state:
                        current_idx = coder_state.current_step_idx
                        steps = coder_state.task_plan.implementation_steps
                        if current_idx > 0 and current_idx <= len(steps):
                            completed_step = steps[current_idx - 1]
                            print(f"Completed Step {current_idx}/{len(steps)}: Written modifications to {completed_step.filepath}")
                        if state_update.get("status") == "DONE":
                            print("Coder agent has completed all steps.")
        print("\n" + "="*50)
        print("Execution completed successfully!")
        
    except Exception as e:
        print(f"\nError during execution: {e}", file=sys.stderr)
        print("Please check your GROQ_API_KEY and API limits.", file=sys.stderr)

if __name__ == "__main__":
    main()
