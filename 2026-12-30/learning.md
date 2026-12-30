# Learning Notes: Function Calling

## Main idea
The model does not run code. It asks for a function, and my Python code runs it.

## Key terms
- **Tool definition:** the name, description and inputs of a function, given to the model.
- **Parameter schema:** says which inputs are needed and their types.
- **Tool selection:** the model reads the descriptions and chooses a tool, or none.
- **Arguments:** the input values the model writes as JSON.
- **Tool result:** sent back to the model with the role `tool`, so it can answer.
- **Error handling:** return the error as a result instead of letting the app crash.

## What I learned from testing
- One question can need more than one tool call.
- The model may do easy maths itself instead of using the calculator.
- A tool can run successfully and still give the wrong answer (wrong city).
- The model can add details the tool never returned, so answers need checking.
- Online tools can time out.