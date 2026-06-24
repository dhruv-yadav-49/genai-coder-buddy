from typing import List, Optional
from pydantic import BaseModel, Field

class Step(BaseModel):
    filepath: str = Field(description="Relative path to the file to create or modify.")
    task_description: str = Field(description="Instruction of what should be written in this file.")

class Plan(BaseModel):
    overview: str = Field(description="High level plan overview.")
    steps: List[str] = Field(description="List of steps in the high-level plan.")

class TaskPlan(BaseModel):
    plan: Optional[Plan] = Field(default=None, description="Reference to the high-level plan.")
    implementation_steps: List[Step] = Field(description="Step by step file-level details.")

class CoderState(BaseModel):
    task_plan: TaskPlan = Field(description="The complete task plan.")
    current_step_idx: int = Field(default=0, description="Index of the step currently being executed.")
