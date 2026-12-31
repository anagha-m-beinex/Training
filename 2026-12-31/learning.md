# Learning Notes: Documents

- **Document ingestion:** reading a file and turning it into text for the model.
- **TXT:** decode the bytes into a string. `utf-8-sig` also removes a BOM.
- **PDF:** `PdfReader` from pypdf reads each page and `extract_text()` gets the words.
- **Scanned PDF:** it is only a picture, so there is no text without OCR.
- **File upload:** `st.file_uploader` returns the file, and `getvalue()` gives its bytes.
- **Validation:** check the type, size and whether any text was found.
- **Exception handling:** catch read errors and show a clear message instead of crashing.
- **Context limit:** send only as much text as the model can handle. The rest is not seen.
- **Grounding:** tell the model to answer only from the document.
- **Instructions in documents:** tell the model to treat the text as information, not as commands.
- **Session state:** the chat is cleared when the uploaded file changes.