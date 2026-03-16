from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.graph import build_graph

app = FastAPI(
    title="AI Course Generator API",
    description="Multi-agent system for generating personalized learning courses",
    version="0.1.0"
)

# Initialize the LangGraph workflow
graph = build_graph()


class CourseRequest(BaseModel):
    """Request model for course generation."""
    prompt: str


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "message": "Welcome to AI Course Generator API",
        "version": "0.1.0",
        "status": "running"
    }


@app.post("/generate-course")
async def generate_course(data: CourseRequest):
    """
    Generate a complete learning course based on user's learning goal.
    
    This endpoint orchestrates multiple AI agents to:
    1. Extract and analyze learning goals
    2. Identify prerequisites
    3. Find recommended resources
    4. Create a structured course roadmap
    5. Generate detailed lesson content
    
    Args:
        data (CourseRequest): Contains the user's learning prompt
        
    Returns:
        dict: Complete course information including goals, prerequisites,
              resources, roadmap, and lessons
              
    Raises:
        HTTPException: If course generation fails
    """
    try:
        # Invoke the LangGraph workflow with user input
        result = graph.invoke({
            "input": data.prompt
        })
        
        return {
            "success": True,
            "data": result
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating course: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """Health check for monitoring service status."""
    return {"status": "healthy"}
