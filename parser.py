import os
import json
import google.generativeai as genai
from typing import Dict, Any

# Configure the Gemini API
# The user should set GOOGLE_API_KEY in their environment
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

def parse_exam_content(html_content: str) -> Dict[str, Any]:
    """
    Uses Gemini to extract questions, options, answers and explanations from HTML content.
    """
    if not api_key:
        return {"error": "GOOGLE_API_KEY environment variable not set."}

    model = genai.GenerativeModel("gemini-1.5-flash")
    
    prompt = f"""
    You are an expert exam paper analyzer. Extract all possible multiple-choice questions (MCQs) from the provided HTML/text content below.
    
    Rules:
    1. Identify the exam title if present.
    2. For each question, extract:
       - The question text (include any code blocks or diagrams in text form).
       - A list of options (A, B, C, D, etc.).
       - The correct answer letter (e.g., "A", "B", "C", "D").
       - A detailed explanation of WHY that answer is correct. If the explanation isn't in the text, use your internal knowledge to provide one.
    3. Output ONLY a valid JSON object matching the schema below.
    
    JSON Schema:
    {{
      "exam_title": "Title of the Exam",
      "instructions": ["Point 1", "Point 2"],
      "questions": [
        {{
          "q": "Question text?",
          "opts": ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"],
          "a": "A",
          "explanation": "Detailed explanation goes here."
        }}
      ]
    }}
    
    If no questions are found, return a JSON with an empty list for "questions".
    
    Content to analyze:
    ---
    {html_content}
    ---
    """
    
    try:
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json"
            )
        )
        return json.loads(response.text)
    except Exception as e:
        return {
            "error": f"Error calling Gemini API: {str(e)}",
            "raw_response": response.text if 'response' in locals() else None
        }

if __name__ == "__main__":
    # Test with dummy data
    test_html = "<h1>OS Quiz</h1><p>Q1: What is a process? A) A program in execution B) A static file C) A hardware device D) None. Answer is A.</p>"
    # print(parse_exam_content(test_html))
    pass
