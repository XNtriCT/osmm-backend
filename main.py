import os
import google.generativeai as genai
from fastapi import FastAPI
from pydantic import BaseModel

# Initialize the server
app = FastAPI()

# Securely load your Gemini API Key from Render's vault
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

# Define what the app is sending us
class TaskRequest(BaseModel):
    task: str

@app.post("/generate")
async def generate_post(request: TaskRequest):
    # The Diversity Engine & Marketing Rules
    prompt = f"""
    You are an expert marketer for the social sector. Create an engaging social media post based on this category: {request.task}.
    
    CRITICAL RULES:
    1. The absolute main focus of this post MUST be selling the paid 'AI for Non-profits' course.
    2. You MUST explicitly mention the free bonus included with the course: a complimentary 500+ page companion book containing exactly 484 prompts.
    3. Keep the messaging entirely non-technical. Emphasize that absolutely no prior AI knowledge is required. Do not use the word 'coding'.
    4. Provide honest, direct, fresh, and highly practical marketing copy.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"System Error: {str(e)}"