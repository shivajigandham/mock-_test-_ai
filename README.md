# MockTestAI 🚀

MockTestAI is an automated system that generates interactive, full-featured mock tests from any exam-related URL. It uses **Playwright** for web scraping, **Google Gemini AI** for parsing questions and generating detailed explanations, and **Jinja2** for creating the final interactive HTML mock test.

## 🌟 Features

- **Automated Scraping:** Handles dynamic websites using Playwright.
- **AI-Powered Extraction:** Automatically identifies questions, options, and correct answers.
- **Detailed Explanations:** AI generates (or extracts) thorough explanations for every answer.
- **Interactive Interface:** Features a countdown timer, question palette, progress bar, and instant results with detailed analysis.
- **Mobile Responsive:** Clean, modern UI that works on all devices.

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python)
- **Scraping:** Playwright
- **AI:** Google Gemini 1.5 Flash
- **Templating:** Jinja2
- **Frontend:** Tailwind CSS & Vanilla JavaScript

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9+
- Google Gemini API Key ([Get it here](https://aistudio.google.com/app/apikey))

### 2. Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browser
playwright install chromium
```

### 3. Setup API Key
Set your Gemini API key as an environment variable:
```bash
# Windows (PowerShell)
$env:GOOGLE_API_KEY = "your_api_key_here"

# Linux/macOS
export GOOGLE_API_KEY="your_api_key_here"
```

### 4. Running the App
```bash
cd mock-test-ai
python main.py
```
The application will be available at `http://localhost:8000`.

## 📁 Project Structure
- `main.py`: FastAPI backend and routes.
- `scraper.py`: Logic for fetching and cleaning website content.
- `parser.py`: Communication with Gemini AI to extract structured JSON.
- `generator.py`: Logic for injecting AI data into the HTML template.
- `templates/template.html`: The base for the interactive mock test interface.
- `templates/index.html`: The main landing page.
