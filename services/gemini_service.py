import os
import google.generativeai as genai

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

def review_code(code):

    prompt = f"""
You are an AI Code Reviewer.

Analyze the code and return ONLY in the format below.

ERRORS FOUND

1. [Error Type]
Description

2. [Error Type]
Description

CORRECTED CODE

<corrected code only>

Rules:
- Keep output short and precise.
- Do not explain theory.
- Do not write introductions.
- Do not write conclusions.
- Do not write comments inside corrected code.
- If there are no errors, print:
  No Errors Found
- Detect syntax, logical, runtime, security and performance issues.
- For logical errors such as infinite loops, clearly state the exact mistake.

Code:

{code}
"""

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"Gemini Error:\n\n{str(e)}"