# AI Code Reviewer

A web app that reviews code and flags syntax, logical, runtime, security, and performance issues, powered by Google's Gemini API.

## Features
- Paste any code snippet and get an instant structured review
- Detects syntax errors, logical bugs, runtime issues, security flaws, and performance problems
- Returns corrected code alongside the error breakdown
- Clean, no-fluff output — no theory, no long explanations, just the issues and the fix
- Simple web interface (Flask + vanilla JS)

## Tech Stack
- **Backend:** Flask (Python)
- **AI Model:** Google Gemini API (`gemini-2.5-flash`)
- **Frontend:** HTML, CSS, JavaScript

## Project Structure
```
AI-Code-Reviewer/
├── app.py                     # Flask app entry point
├── services/
│   └── gemini_service.py      # Gemini API integration + prompt logic
├── static/
│   ├── script.js               # Frontend logic (API calls)
│   └── style.css               # Styling
├── templates/
│   └── index.html              # Main page
├── requirements.txt
├── .env.example                 # Template for required environment variables
└── .gitignore
```

## Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/YOUR_USERNAME/AI-Code-Reviewer.git
   cd AI-Code-Reviewer
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your API key**
   - Copy `.env.example` to `.env`
   - Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Add it to `.env`:
     ```
     GEMINI_API_KEY=your_actual_key_here
     ```

5. **Run the app**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## How It Works
1. User pastes code into the web interface and submits it.
2. Flask sends the code to `services/gemini_service.py`, which wraps it in a structured prompt.
3. The Gemini API analyzes the code and returns a fixed-format response: errors found (by type) and corrected code.
4. The result is sent back to the frontend and displayed instantly.

## Security Note
This project uses environment variables (`.env`) to keep the API key out of source code. The `.env` file is excluded via `.gitignore` — never commit real API keys to a public repo.

## Future Improvements
- Support for file uploads instead of just pasted code
- Language auto-detection and syntax highlighting
- Review history / saved sessions
- Support for multiple AI providers (Claude, GPT, Gemini) with a toggle
