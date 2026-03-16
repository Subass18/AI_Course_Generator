from langchain_core.prompts import PromptTemplate
from app.services.llm_service import get_llm

prompt = PromptTemplate.from_template(
"""
You are an expert curriculum designer. Identify ALL prerequisites needed to learn {topic}.

IMPORTANT: Provide a detailed, comprehensive list. Do NOT return empty responses.

Include:
1. Mathematical foundations (if applicable) - be specific about which concepts
2. Programming skills needed - list specific languages and concepts
3. Domain knowledge requirements - what background understanding is needed
4. Tools and software - specific tools, libraries, or platforms
5. Any other relevant prerequisites

For each prerequisite, briefly explain WHY it's important.

Format as a well-organized, detailed list with clear explanations.
"""
)

def prereq_agent(state):
    """
    Prerequisite Agent - Identifies required background knowledge.
    
    Args:
        state (dict): Contains 'goal_analysis' key with learning topic
        
    Returns:
        dict: Contains 'prerequisites_list' key with list of prerequisites
    """
    goal = state["goal_analysis"]
    
    formatted_prompt = prompt.format(topic=goal)
    llm = get_llm()
    response = llm.invoke(formatted_prompt)
    print("PREREQ AGENT RESPONSE:", response.content)
    
    return {"prerequisites_list": response.content}
