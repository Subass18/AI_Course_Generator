from langgraph.graph import StateGraph

from app.schemas.course_schema import CourseState
from app.agents.goal_agent import goal_agent
from app.agents.prereq_agent import prereq_agent
from app.agents.resource_agent import resource_agent
from app.agents.planner_agent import planner_agent
from app.agents.lesson_agent import lesson_agent


def build_graph():
    """
    Builds and compiles the LangGraph workflow for course generation.
    
    The workflow follows a sequential pipeline:
    1. Goal Agent - Extract learning objectives
    2. Prerequisite Agent - Identify required background knowledge
    3. Resource Agent - Find learning materials
    4. Planner Agent - Create course roadmap
    5. Lesson Agent - Generate detailed lessons
    
    Returns:
        Compiled LangGraph workflow
    """
    # Initialize the state graph
    graph = StateGraph(CourseState)
    
    # Add all agent nodes to the graph
    graph.add_node("goal", goal_agent)
    graph.add_node("prereq", prereq_agent)
    graph.add_node("resources", resource_agent)
    graph.add_node("planner", planner_agent)
    graph.add_node("lesson", lesson_agent)
    
    # Set the entry point (first node to execute)
    graph.set_entry_point("goal")
    
    # Define the edges (flow between nodes)
    graph.add_edge("goal", "prereq")
    graph.add_edge("prereq", "resources")
    graph.add_edge("resources", "planner")
    graph.add_edge("planner", "lesson")
    
    # Compile the graph into an executable workflow
    return graph.compile()
