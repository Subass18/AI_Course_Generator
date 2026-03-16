from langchain_core.prompts import PromptTemplate
from app.services.llm_service import get_llm

prompt = PromptTemplate.from_template(
"""
You are an expert educational resource curator. Find the BEST learning resources for {topic}.

IMPORTANT: Provide specific, high-quality resources with detailed information. Do NOT return empty or generic responses.

Include these categories:
1. Online Courses (Coursera, edX, Udemy, freeCodeCamp, etc.) - provide course names and instructors
2. Books (textbooks and practical guides) - include author names and why each book is valuable
3. YouTube Channels and Video Tutorials - specific channel names and what they cover
4. Documentation and Official Resources - official websites, docs, guides
5. Practice Platforms and Projects - where to practice (Kaggle, LeetCode, GitHub projects, etc.)

For EACH resource, provide:
- Name (be specific!)
- Author/Instructor/Creator
- Detailed description of what it covers
- Why it's recommended for this topic
- Difficulty level (beginner/intermediate/advanced)

Provide at least 3-5 resources per category. Be specific and actionable!
"""
)

def resource_agent(state):
    """
    Resource Agent - Finds recommended learning resources.
    
    Args:
        state (dict): Contains 'goal_analysis' key with learning topic
        
    Returns:
        dict: Contains 'resources_list' key with curated learning resources
    """
    goal = state["goal_analysis"]
    
    formatted_prompt = prompt.format(topic=goal)
    llm = get_llm()
    response = llm.invoke(formatted_prompt)
    print("RESOURCE AGENT RESPONSE:", response.content)
    
    return {"resources_list": response.content}
