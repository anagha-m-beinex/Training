# LLM Chatbot (Python + Streamlit + Groq)

A basic AI chatbot built with Python and Streamlit, using the `openai/gpt-oss-20b` model through the Groq API. It was built to practise LLM fundamentals: API integration, chat history, temperature and output token limits.

## Features
- Chat window that keeps the conversation history
- Sliders for temperature and max output tokens
- Clear conversation button
- API key loaded from `.env`

## Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit chatbot |
| `LLM_Fundamentals.ipynb` | Tokens, context window, parameters |
| `LLM_API_Practice.ipynb` | Calling the Groq API |
| `learning.md` | Learning notes |

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```
Create a key at https://console.groq.com/keys and add it to `.env`:

```
GROQ_API_KEY=your_key_here
```

## Run
```powershell
streamlit run app.py
```
Open http://localhost:8501. For the notebooks, choose the `.venv` kernel in VS Code.

## Testing and Observations

| Test | Settings | Observation |
|---|---|---|
| Basic question | Temperature 1.0, 1024 tokens | Explained an API clearly with an analogy and an example |
| Chat history | Temperature 1.3, 1024 tokens | Recalled the name given earlier in the chat |
| Temperature | 0.0, 0.8, 1.5 | Wording changed, the idea stayed similar |
| Output limit | 256 and 2048 tokens | 256 cut the list short, 2048 completed all 40 items |

### 1. Basic question
**Prompt:** "Explain what an API is in simple words, with one example."

The model used a restaurant waiter analogy, then a weather app example. The answer was structured and easy to follow.

![Basic question](screenshots/Screenshot%20%28637%29.png)

![Basic question](screenshots/Screenshot%20%28638%29.png)

### 2. Chat history
**Prompts:** "My name is Anagha." followed by "What is my name?"

The model answered correctly. It has no memory of its own between API calls; the app sends the earlier messages with every request.

![Chat history](screenshots/Screenshot%20%28639%29.png)

### 3. Temperature
**Prompt:** "Write a one-line slogan for a kirana shop." (new chat each time, 1024 tokens)

| Temperature | Response |
|---|---|
| 0.0 | Freshness at Your Doorstep—Every Aisle, Every Need! |
| 0.8 | Fresh finds, friendly smiles—your neighborhood kirana, always a step away! |
| 1.5 | Your neighborhood’s fresh finds, every aisle a little home. |

All three focused on freshness or closeness. The 1.5 response used a less usual phrase. One run per setting is too few to conclude how strong the effect of temperature is.

![Temperature 0.0](screenshots/Screenshot%20%28640%29.png)

![Temperature 0.8](screenshots/Screenshot%20%28641%29.png)

![Temperature 1.5](screenshots/Screenshot%20%28642%29.png)

### 4. Max output tokens
**Prompt:** "List 40 fruits, numbered, with a one-line description of each." (temperature 0.7)

At 256 tokens the reply stopped before reaching 40. At 2048 tokens it listed all 40. A token limit cuts the reply off; it does not make the model write a shorter answer.

**256 tokens (start of the reply)**

![256 tokens](screenshots/Screenshot%20%28644%29.png)

**2048 tokens**

![2048 tokens](screenshots/Screenshot%20%28645%29.png)

![2048 tokens](screenshots/Screenshot%20%28646%29.png)

![2048 tokens](screenshots/Screenshot%20%28647%29.png)

![2048 tokens](screenshots/Screenshot%20%28648%29.png)

## Key Learnings
- The limit must suit the task: long lists need more output tokens.
- Chat history has to be sent by the application.
- Model output should be checked. In the fruit list, item 35 calls noni a "coconut-apple", which is not accurate.
- The API key stays in `.env`, which is excluded from Git.