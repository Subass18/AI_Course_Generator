from typing import TypedDict, Annotated, List
import operator

class CourseState(TypedDict):
    """
    State definition for the course generation workflow.
    
    The state flows through each agent in sequence, accumulating information.
    """
    input: str  # User's initial learning request
    goal_analysis: str  # Extracted learning goal from goal_agent
    prerequisites_list: str  # Prerequisites from prereq_agent
    resources_list: str  # Learning resources from resource_agent
    roadmap_plan: str  # Course roadmap from planner_agent
    lessons_content: str  # Detailed lessons from lesson_agent
