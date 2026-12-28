# Learning Notes

## Prompt Engineering
- **Message roles:** system sets the behaviour, user asks, assistant replies.
- **Prompt basics:** say clearly what you want, give context and mention the format.
- **Zero-shot:** asking without examples.
- **Few-shot:** showing a few examples before asking.
- **Chain-of-thought:** asking the model to solve step by step.
- **Context management:** keeping only the useful or recent messages so the chat does not grow too long.

## What I observed
- The system prompt changed the tone: teacher, developer and pirate replies were very different.
- Zero-shot was enough for easy labelling. Few-shot gave the same answers on the review task.
- Direct and step-by-step answers were both correct. The steps made checking easier.
- The model knows earlier messages only when they are sent again.
- Clearing or trimming the chat removes that information.