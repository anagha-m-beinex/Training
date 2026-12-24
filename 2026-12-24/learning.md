# Learning Notes

## LLM
A model trained on a large amount of text. It predicts the next token again and again to build a reply.

## Tokens
Small pieces of text: a word, part of a word or punctuation. Limits and cost are counted in tokens.

## Context window
The maximum number of tokens the model can handle at once (input and output). The API remembers nothing, so the app sends the chat history every time.

## Parameters
- **Temperature:** low is more predictable, high is more varied.
- **Top-p:** picks only from the most likely tokens whose probabilities add up to p.
- **Max output tokens:** the upper limit for the reply. A reply that hits it gets cut off.

## API integration
Create a Groq client, send a list of messages, read `choices[0].message.content`.

## API key security
The key is stored in `.env`, which is listed in `.gitignore`. Only `.env.example` is committed.

## What I observed
- One request used 81 prompt + 160 completion = 241 tokens.
- The token IDs in the model's tokenization example were made up. The real IDs are the ones `tiktoken` prints.
- In an earlier weather example, the chatbot turned 285.32 K into 68°F. The correct value is about 54°F.
- In an earlier test, it gave the correct date, though my app does not send one. It was probably added on the server side.

## Temperature experiment
| Temperature | Prompt | Result |
|---|---|---|
| 0.2 | Name for an AI learning assistant | MentorMind |
| 0.7 | Name for an AI learning assistant | MentorMuse |
| 1.0 | Name for an AI learning assistant | AetherTutor |
| 0.0 | Slogan for a kirana shop | "Freshness at Your Doorstep—Every Aisle, Every Need!" |
| 0.8 | Slogan for a kirana shop | "Fresh finds, friendly smiles—your neighborhood kirana, always a step away!" |
| 1.5 | Slogan for a kirana shop | "Your neighborhood’s fresh finds, every aisle a little home." |

The three slogans were different, but all used a similar idea. With one run each, I cannot say the difference came only from temperature.

## Token limit experiment
Prompt: "List 40 fruits, numbered, with a one-line description of each."

| Max output tokens | Result |
|---|---|
| 256 | Cut off before reaching 40 |
| 2048 | All 40 listed |

## Chat history
I told the chatbot my name and then asked for it. It answered correctly because the app sends the earlier messages again.

## Context window experiment
Prompt tokens grew from 78 to 110 to 186 over three turns, because the earlier messages were sent again each time.

## Top-p experiment
| top_p | Three runs |
|---|---|
| 0.1 | Mango Lassi every time |
| 1.0 | Mango Lassi every time |

Changing top-p made no visible difference here, probably because one answer was far more likely than the others.