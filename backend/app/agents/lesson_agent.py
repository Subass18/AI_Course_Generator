from langchain_core.prompts import PromptTemplate
from app.services.llm_service import get_llm

prompt = PromptTemplate.from_template(
"""
You are an expert educator and curriculum developer. Generate COMPREHENSIVE, DETAILED lesson content for this roadmap.

IMPORTANT: Provide SUBSTANTIAL content with real educational value. Do NOT return empty or minimal responses!

Learning Roadmap:
{roadmap}

For EACH topic/day in the roadmap, create detailed lesson content including:

1. CONCEPT EXPLANATION (Write 2-3 substantial paragraphs)
   - Clear, thorough definition of the concept
   - Why it's important and how it's used in practice
   - How it fits into the bigger picture of the subject
   - Common misconceptions to avoid

2. DETAILED EXAMPLES (Provide multiple concrete examples)
   - Step-by-step worked examples with full explanations
   - Code snippets with line-by-line explanations (if applicable)
   - Real-world applications and case studies
   - Visual descriptions or analogies to aid understanding

3. PRACTICE EXERCISES (Create 3-5 specific exercises)
   - Beginner exercise: Simple application of the concept
   - Intermediate challenge: More complex problem requiring deeper understanding
   - Advanced problem: Real-world scenario or project
   - Include hints or solution approaches for each exercise

4. KEY TAKEAWAYS (Comprehensive summary)
   - 5-7 main points that students must remember
   - Common mistakes and how to avoid them
   - Tips for mastery and further learning
   - Resources for deeper dive

CRITICAL REQUIREMENTS:
- Write in an engaging, educational tone
- Use clear headings and subheadings
- Provide SPECIFIC details, not generic statements
- Include practical, actionable information
- Make it comprehensive enough for self-study

Generate content that would take 30-60 minutes to study thoroughly!
"""
)

def lesson_agent(state):
    """
    Lesson Generator Agent - Creates detailed lesson content.
    
    Args:
        state (dict): Contains 'roadmap_plan' key with course structure
        
    Returns:
        dict: Contains 'lessons_content' key with comprehensive lesson content
    """
    roadmap = state["roadmap_plan"]
    
    formatted_prompt = prompt.format(roadmap=roadmap)
    llm = get_llm()
    response = llm.invoke(formatted_prompt)
    print("LESSON AGENT RESPONSE:", response.content)
    
    return {"lessons_content": response.content}
