# Structured Output Chatbot (Python + Streamlit + Groq + Pydantic)

A copy of the earlier chatbot that can also turn resume text into validated JSON.

## Features
- Switch between normal chat and structured JSON mode
- Resume extraction: name, education, skills, work experience
- Pydantic validation, with "Not found" for missing details
- System prompt (normal chat), history, clear button, temperature and token sliders

## Setup and Run (Windows PowerShell)
```powershell
cd 2026-12-29
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env    # add your Groq key
streamlit run app.py
```

## Extraction Prompt
> Extract name, education, skills and work experience from the resume text. Use only facts in the text. If something is missing, use null or an empty list.

## Sample Inputs and JSON Responses
These are from `Structured_Outputs.ipynb`.

### Complete resume
```text
Anu Thomas
B.Tech Computer Science, 2025
Skills: Python, FastAPI, PostgreSQL
Backend Intern at Acme Labs, Jan 2026 to Jun 2026
```
Response:
```json
{
  "name": "Anu Thomas",
  "education": [
    "B.Tech Computer Science, 2025"
  ],
  "skills": [
    "Python",
    "FastAPI",
    "PostgreSQL"
  ],
  "work_experience": [
    {
      "company": "Acme Labs",
      "role": "Backend Intern",
      "duration": "Jan 2026 to Jun 2026"
    }
  ]
}
```

### Missing details
```text
I am Rahul. I know Java and React.
```
Response:
```json
{
  "name": "Rahul",
  "education": [],
  "skills": [
    "Java",
    "React"
  ],
  "work_experience": []
}
```

### Not a resume
```text
The weather is nice today.
```
Response:
```json
{
  "name": null,
  "education": [],
  "skills": [],
  "work_experience": []
}
```

## Observations
- The complete resume was extracted with all fields correct.
- Missing details came back as empty lists, not guesses.
- Text that was not a resume gave null and empty lists.
- Invalid JSON and missing keys were rejected by Pydantic (see the notebook).

## Screenshots

### Normal conversation
Prompts: "Suggest two easy breakfast ideas." then "Which one is quicker to make?"

Response: it suggested Peanut-Butter Banana Toast and Yogurt Parfait, then picked the toast as quicker (about 2-3 minutes). This shows chat history still works.

![Screenshot 665](screenshots/Screenshot%20%28665%29.png)

![Screenshot 666](screenshots/Screenshot%20%28666%29.png)

### Structured response: complete resume
Input: "Name: Neha Joseph, Education: BCA, 2024, Skills: HTML, CSS, JavaScript, Work: Web Intern at Bright Tech, Mar 2025 to Aug 2025"

All fields were extracted correctly.

![Screenshot 667](screenshots/Screenshot%20%28667%29.png)

### Structured response: missing details
Input: "My name is Arjun. I know Python and Excel."

Education and work experience show "Not found".

![Screenshot 668](screenshots/Screenshot%20%28668%29.png)

### Structured response: not a resume
Input: "I like drinking tea in the morning."

A warning is shown and nothing is made up.

![Screenshot 669](screenshots/Screenshot%20%28669%29.png)