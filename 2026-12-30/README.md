# Function Calling Chatbot (Python + Streamlit + Groq)

A chatbot that can use two tools: a **calculator** and a **weather tool** (Open-Meteo, no key needed). It is a copy of the earlier chatbot with function calling added.

## How it works
1. The app sends your question and the list of tools to the model.
2. The model picks a tool and writes the inputs (arguments).
3. Python runs the function.
4. The result goes back to the model, which writes the answer.

## Features
- The model chooses the tool by itself (Normal chat mode)
- Shows the tool used, its arguments and output
- Handles divide by zero, missing inputs, unknown city and network errors
- Earlier features still work: history, system prompt, structured JSON mode, clear button, sliders

## Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit chatbot |
| `tools.py` | The two tools and the tool-calling loop |
| `schema.py` | Resume model for structured mode |
| `Function_Calling.ipynb` | Practice examples with explanations |
| `learning.md` | Learning notes |

## Setup and Run (Windows PowerShell)
```powershell
cd 2026-12-30
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env    # add your Groq key
streamlit run app.py
```

## Sample Prompts and Results
| Prompt | Tool | Arguments | Tool output | Response |
|---|---|---|---|---|
| What is 45 multiplied by 12? | calculator | `a: 45, b: 12, operation: multiply` | `result: 540` | 45 multiplied by 12 equals 540 |
| What is the weather in Palakkad now? | get_weather | `city: Palakkad` | `country: India, temperature_c: 33.6, wind_kmh: 18.4` | Gave the temperature and wind |
| Give me one tip to stay focused while studying. | none | - | - | Suggested the Pomodoro technique |
| What is 10 divided by 0? | calculator | `a: 10, b: 0, operation: divide` | `error: Cannot divide by zero` | Explained that it is not possible |

### Error handling (functions run directly)
| Test | Output |
|---|---|
| Divide by zero | `Cannot divide by zero` |
| Missing input | `Tool failed: KeyError('b')` |
| City name that does not exist | `City not found` |

## Observations
- The model picked the right tool and used none for general questions.
- "18 times 6, then subtract 9" used the calculator twice (108, then 99).
- "Temperature in Delhi, add 5" used only the weather tool; the model added 5 itself.
- "How warm is Chennai now?" followed by "And Bengaluru?" worked because of chat history.

## Challenges
- **Wrong city:** an early test of "Kochi" returned 9.8 °C, most likely Kochi in Japan. I added the country to the output and an optional `country_code` input. Later tests used Thrissur and Palakkad, which returned India.
- **Network timeout:** one weather request timed out during an earlier run. The error was caught and the program did not crash.
- **Extra guesses:** the Palakkad answer added "likely warm and humid", although the tool returns no humidity.
- The calculator takes two numbers at a time, so longer sums need several calls.

## Screenshots
### Calculator used twice
![Screenshot 671](screenshots/Screenshot%20%28671%29.png)

![Screenshot 672](screenshots/Screenshot%20%28672%29.png)

### Weather tool
![Screenshot 673](screenshots/Screenshot%20%28673%29.png)

![Screenshot 674](screenshots/Screenshot%20%28674%29.png)

### Chat history with tools
![Screenshot 675](screenshots/Screenshot%20%28675%29.png)

![Screenshot 676](screenshots/Screenshot%20%28676%29.png)

### No tool needed
![Screenshot 677](screenshots/Screenshot%20%28677%29.png)

![Screenshot 678](screenshots/Screenshot%20%28678%29.png)

### Structured JSON mode
![Screenshot 679](screenshots/Screenshot%20%28679%29.png)