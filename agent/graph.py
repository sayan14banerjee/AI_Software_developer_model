from dotenv import load_dotenv
from langchain.globals import set_verbose, set_debug
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from .prompts import *
from .states import *
from .tools import *

load_dotenv()

from langgraph.constants import END
from langgraph.graph import StateGraph

load_dotenv()
set_verbose(True)
set_debug(True)

llm = ChatGroq(model="llama-3.3-70b-versatile")


def planner_agent(state: dict) -> dict:
    user_prompt = state["user_prompt"]
    response = llm.with_structured_output(Plan).invoke(planner_prompt(user_prompt))
    return {"plan": response}


def architect_agent(state: dict) -> dict:
    plan: Plan = state["plan"]
    resp = llm.with_structured_output(TaskPlan).invoke(
        architect_prompt(plan=plan)
    )
    if resp is None:
        raise ValueError("Architect did not return a valid response.")

    resp.plan = plan
    print(resp.model_dump_json())
    return {"task_plan": resp}


def coder_agent(state: dict) -> dict:
    """LangGraph tool-using coder agent."""
    coder_state: CoderState = state.get("coder_state")
    if coder_state is None:
        coder_state = CoderState(task_plan=state["task_plan"], current_step_idx=0)

    steps = coder_state.task_plan.implementation_steps

    if coder_state.current_step_idx >= len(steps):
        print(f"✅ All {len(steps)} tasks completed!")
        return {"coder_state": coder_state, "status": "DONE"}

    current_task = steps[coder_state.current_step_idx]
    print(f"\n🔨 Working on step {coder_state.current_step_idx + 1}/{len(steps)}")
    print(f"   File: {current_task.filepath}")
    print(f"   Task: {current_task.task_description}\n")

    try:
        existing_content = read_file.run(current_task.filepath)
    except Exception as e:
        print(f"⚠️  Could not read file (might be new): {e}")
        existing_content = ""

    system_prompt = coder_system_prompt()
    user_prompt = (
        f"Task: {current_task.task_description}\n"
        f"File: {current_task.filepath}\n"
        f"Existing content:\n{existing_content if existing_content else '(New file)'}\n\n"
        "Use write_file(path, content) to save your changes. "
        "Make sure to write the COMPLETE file content, not just snippets."
    )

    coder_tools = [read_file, write_file, list_files, get_current_directory]

    react_agent = create_react_agent(llm, coder_tools)

    try:
        response = react_agent.invoke({
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        })

        print(f"✅ Completed step {coder_state.current_step_idx + 1}")

    except Exception as e:
        print(f"❌ Error in coder agent: {e}")
        # You might want to handle this differently based on your needs

    coder_state.current_step_idx += 1

    if coder_state.current_step_idx >= len(steps):
        return {"coder_state": coder_state, "status": "DONE"}
    else:
        return {"coder_state": coder_state, "status": "CONTINUE"}


init_project_root()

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
    print("🚀 Starting AI Software Developer Agent...\n")
    result = agent.invoke(
        {"user_prompt": "Build a simple todo web application"},
        {"recursion_limit": 100}
    )
    print("\n✨ Final State:", result)
