# Learning Notes

- **Text vs JSON:** text is easy to read. JSON has fixed keys that code can use.
- **Prompting for JSON:** name the keys and say what to do when data is missing.
- **Structured outputs:** a JSON schema makes the model follow the structure. It does not guarantee the facts are right.
- **Pydantic:** `BaseModel` defines fields and types and checks the data.
- **Missing fields:** `str | None` allows null. Lists can be empty.
- **Invalid responses:** catch `ValidationError` and show a clear message.
- **Information extraction:** pulling named details out of free text.

## What I observed
- A normal prompt gave long free text. Asking for JSON gave fixed keys.
- Missing details came back as null or empty lists.
- Text that was not a resume did not produce made-up data.
- Pydantic rejected broken JSON, missing keys and plain text replies.
- A valid structure does not prove the facts are right, so they still need checking.