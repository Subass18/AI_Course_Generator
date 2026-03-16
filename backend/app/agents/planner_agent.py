from langchain_core.prompts import PromptTemplate
from app.services.llm_service import get_llm

prompt = PromptTemplate.from_template(
"""
You are an expert instructional designer. Create a comprehensive {days}-day learning roadmap for {topic}.

IMPORTANT: Provide DETAILED daily plans with specific topics. Do NOT use placeholders like "[Topic]" - always fill in actual content!

Structure the roadmap as follows:

WEEK 1 (Days 1-7): FOUNDATIONS
Day 1: [Specific topic name] - [2-3 sentences describing what will be learned]
Day 2: [Specific topic name] - [2-3 sentences describing what will be learned]
...continue for all 7 days

WEEK 2 (Days 8-14): CORE CONCEPTS  
Day 8: [Specific topic name] - [2-3 sentences describing what will be learned]
Day 9: [Specific topic name] - [2-3 sentences describing what will be learned]
...continue for all 7 days

WEEK 3 (Days 15-21): ADVANCED TOPICS
Day 15: [Specific topic name] - [2-3 sentences describing what will be learned]
Day 16: [Specific topic name] - [2-3 sentences describing what will be learned]
...continue for all 7 days

WEEK 4 (Days 22-{days}): PROJECTS AND APPLICATIONS
Day 22: [Specific topic name] - [2-3 sentences describing what will be learned]
Day 23: [Specific topic name] - [2-3 sentences describing what will be learned]
...continue until Day {days}

CRITICAL REQUIREMENTS:
- Every single day must have a SPECIFIC topic name (not "Introduction" but "Introduction to [specific concept]")
- Each day needs 2-3 sentences explaining WHAT will be learned
- Progression should be logical: basics → intermediate → advanced → projects
- Include hands-on practice days
- Build complexity gradually

Make it comprehensive and actionable!
"""
)

def planner_agent(state):
    """
    Course Planner Agent - Creates structured learning roadmap.
    
    Args:
        state (dict): Contains 'goal_analysis' key with learning topic
        
    Returns:
        dict: Contains 'roadmap_plan' key with day-by-day course structure
    """
    goal = state["goal_analysis"]
    days = 30  # Default duration
    
    formatted_prompt = prompt.format(topic=goal, days=days)
    llm = get_llm()
    response = llm.invoke(formatted_prompt)
    print("PLANNER AGENT RESPONSE:", response.content)
    
    return {"roadmap_plan": response.content}
