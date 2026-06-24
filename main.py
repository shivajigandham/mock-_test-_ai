import os
import uuid
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import asyncio

# Import our custom modules
from scraper import scrape_url
from parser import parse_exam_content
from generator import generate_mock_test

app = FastAPI()

# Setup paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

if not os.path.exists(STATIC_DIR):
    os.makedirs(STATIC_DIR)

# Serve static files (generated tests)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

templates = Jinja2Templates(directory=TEMPLATES_DIR)

class GenerateRequest(BaseModel):
    url: str

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/generate")
async def generate_test(req: GenerateRequest):
    try:
        url = req.url
        print(f"Generating test for URL: {url}")
        
        # Step 1: Scrape
        html_content = await scrape_url(url)
        if html_content.startswith("Error"):
            return JSONResponse(status_code=400, content={"success": False, "error": html_content})
        
        # Step 2: Parse with AI
        # Note: This is a synchronous call in parser.py, wrap in run_in_executor if needed
        loop = asyncio.get_event_loop()
        json_data = await loop.run_in_executor(None, parse_exam_content, html_content)
        
        if "error" in json_data:
            return JSONResponse(status_code=500, content={"success": False, "error": json_data["error"]})
        
        # Step 3: Generate HTML
        filename = f"test_{uuid.uuid4().hex[:8]}.html"
        file_path = os.path.join(STATIC_DIR, filename)
        
        generate_mock_test(json_data, file_path)
        
        return {
            "success": True, 
            "file_url": f"/static/{filename}",
            "title": json_data.get("exam_title", "Generated Test")
        }
        
    except Exception as e:
        print(f"Exception during generation: {str(e)}")
        return JSONResponse(status_code=500, content={"success": False, "error": str(e)})

if __name__ == "__main__":
    import uvicorn
    # Make sure to set GOOGLE_API_KEY before running
    uvicorn.run(app, host="0.0.0.0", port=8000)
