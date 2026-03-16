from langchain_core.prompts import PromptTemplate
from app.services.llm_service import get_llm

prompt = PromptTemplate.from_template(
"""
You are an expert learning goal analyst. Extract detailed information from the user's learning request.

User request:
{input}

IMPORTANT: Provide a comprehensive analysis with specific details. Do NOT return empty or minimal responses.

Extract and return the following in a clear, structured format:
- topic: The main subject/topic to learn (be specific)
- duration_days: Number of days for the learning plan
- level: Current skill level (beginner/intermediate/advanced)

Example output:
Topic: Machine Learning
Duration: 30 days
Level: Beginner

Provide substantive content that clearly describes the learning goal.
"""
)

def goal_agent(state):
    """
    Goal Analyzer Agent - Extracts learning goal details from user input.
    
    Args:
        state (dict): Contains 'input' key with user's learning request
        
    Returns:
        dict: Contains 'goal_analysis' key with extracted learning goal
    """
    formatted_prompt = prompt.format(input=state["input"])
    llm = get_llm()
    response = llm.invoke(formatted_prompt)
    print("GOAL AGENT RESPONSE:", response.content)
    return {"goal_analysis": response.content}
