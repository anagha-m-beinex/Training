# Prompt Engineering Chatbot (Python + Streamlit + Groq)

A copy of the earlier chatbot with a configurable system prompt, plus prompt engineering practice.

## Features
- Configurable system prompt
- Conversation history using Streamlit session state
- Clear conversation button
- Temperature and max output token sliders

## Files
| File | Purpose |
|---|---|
| `app.py` | Chatbot with system prompt |
| `Prompt_Engineering.ipynb` | Prompting techniques |
| `learning.md` | Learning notes |

## Setup (Windows PowerShell)
```powershell
cd 2026-12-28
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```
Add your Groq key to `.env`.

## Run
```powershell
streamlit run app.py
```

## Prompts and Responses (notebook, temperature 0)

### System prompt
Question: "What is a database?"

```text
You are a teacher. Explain to a 10 year old in 2 lines.
A database is like a giant digital filing cabinet where you can store, organize, and look up lots of information—just like keeping your school notes, game scores, or favorite recipes in neat folders. When you need something, the database quickly finds it for you, so you don’t have to search through a pile of paper. 

You are a senior developer. Answer technically in 2 lines.
A database is a structured collection of data managed by a Database Management System (DBMS) that supports storage, retrieval, and manipulation through query languages like SQL. It enforces integrity, concurrency, and durability via ACID properties, enabling efficient data access and transaction processing.
```

### Zero-shot
```text
Say if each review is POSITIVE or NEGATIVE.
1. The mangoes were sweet and fresh.
2. The delivery was very late.
3. I will order from this shop again.
```

Response:
```text
1. POSITIVE  
2. NEGATIVE  
3. POSITIVE
```

### Few-shot
```text
Examples:
Review: The rice was very good. -> POSITIVE
Review: The packet was torn. -> NEGATIVE
Review: Friendly staff and quick service. -> POSITIVE

Say if each review is POSITIVE or NEGATIVE.
1. The mangoes were sweet and fresh.
2. The delivery was very late.
3. I will order from this shop again.
```

Response:
```text
1. POSITIVE  
2. NEGATIVE  
3. POSITIVE
```

### Direct and chain-of-thought
```text
Rice is Rs 60 per kg. Anu buys 2.5 kg rice and 3 salt packets at Rs 22 each. She pays Rs 500. What is the change?
```

- Direct ("Reply with only the amount"): 284
- Chain-of-thought ("Solve step by step"), shortened: 150 + 66 = 216, and 500 - 216 = 284

## Comparison
| Technique | Accuracy | Relevance | Quality |
|---|---|---|---|
| Zero-shot | 3 of 3 correct | Only labels | Clear numbered list |
| Few-shot | 3 of 3 correct | Only labels | Same as zero-shot |
| Direct | Correct | Only the amount | Quick, no working shown |
| Chain-of-thought | Correct | On topic | Longer, easy to check |
| System prompt | Both correct | Matched the audience | Simple for a child, technical for a developer |

The review task was easy, so examples made no difference. These are single runs.

## Chatbot Screenshots

### System prompt
Prompt: "Reply like a pirate in one line." Question: "What is an API?" The bot answered like a pirate.

![Screenshot 649](screenshots/Screenshot%20%28649%29.png)

### Conversation history
"I have a dog named Bruno." then "He is 9 years old." then "What is my dog's name and age?" The bot answered Bruno, 9 years old.

![Screenshot 660](screenshots/Screenshot%20%28660%29.png)

![Screenshot 661](screenshots/Screenshot%20%28661%29.png)

### Clear conversation
After telling the bot about a friend's birthday and clearing the chat, it no longer knew who "her" was.

![Screenshot 650](screenshots/Screenshot%20%28650%29.png)

![Screenshot 651](screenshots/Screenshot%20%28651%29.png)

### Zero-shot
Three shop messages labelled ORDER, COMPLAINT and QUESTION, all correct.

![Screenshot 652](screenshots/Screenshot%20%28652%29.png)

### Few-shot
"Mango -> Yellow, Apple -> Red, Grapes -> Green, Orange ->" gave "Orange -> Orange", following the pattern.

![Screenshot 653](screenshots/Screenshot%20%28653%29.png)

### Chain-of-thought
"A box has 12 chocolates. I eat 4, then my friend gives me 6 more. I share all of them equally with my sister. How many does each of us get?" Both the direct and step-by-step prompts answered 7.

![Screenshot 656](screenshots/Screenshot%20%28656%29.png)

![Screenshot 657](screenshots/Screenshot%20%28657%29.png)

![Screenshot 658](screenshots/Screenshot%20%28658%29.png)

![Screenshot 659](screenshots/Screenshot%20%28659%29.png)