import json
from jinja2 import Environment, FileSystemLoader
import os

def generate_mock_test(data: dict, output_path: str):
    """
    Takes the JSON data from Gemini and generates an interactive HTML mock test.
    """
    # Initialize Jinja2 environment
    template_dir = os.path.join(os.path.dirname(__file__), 'templates')
    env = Environment(loader=FileSystemLoader(template_dir))
    template = env.get_template('template.html')

    # Prepare data for injection
    context = {
        "exam_title": data.get("exam_title", "AI Mock Test"),
        "instructions": data.get("instructions", [
            "Select the best answer for each question.",
            "Click Submit to see your score and explanations.",
            "Use the sidebar to jump between questions."
        ]),
        "questions_json": json.dumps(data.get("questions", [])),
    }

    # Render template
    output_html = template.render(context)

    # Save to file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(output_html)
    
    return output_path

if __name__ == "__main__":
    # Test
    sample_data = {
        "exam_title": "Python Basics Quiz",
        "instructions": ["Answer all questions.", "No negative marking."],
        "questions": [
            {
                "q": "What is the output of print(2**3)?",
                "opts": ["A) 6", "B) 8", "C) 9", "D) 12"],
                "a": "B",
                "explanation": "2**3 is 2 to the power of 3, which is 8."
            }
        ]
    }
    # generate_mock_test(sample_data, "test_output.html")
    pass
