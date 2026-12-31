# Document Chatbot (Python + Streamlit + Groq + pypdf)

A chatbot that reads PDF and TXT files, summarizes them and answers questions from them. It is a copy of the earlier chatbot with document upload added.

## How it works
1. You upload a PDF or TXT file.
2. The app checks it and extracts the text (`pypdf` for PDF).
3. The text is cut to 12,000 characters if it is longer.
4. The model gets the text with a rule to answer only from it.

## Features
- Upload a PDF or TXT file and see the extracted text
- Summarize button and questions based on the document
- Says when information is not in the document
- Clear messages for empty, damaged, unsupported, scanned or oversized (over 5 MB) files
- Warning when a long document is cut
- Earlier features: chat history, tools, structured JSON mode, system prompt, sliders, clear button

With a document uploaded, the system prompt, temperature and tools still work, and document facts come only from the document.

## Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit chatbot |
| `documents.py` | File reading, validation and context limit |
| `tools.py` | Calculator and weather tools |
| `schema.py` | Resume model for structured mode |
| `Document_Processing.ipynb` | Practice examples with explanations |
| `learning.md` | Learning notes |

## Setup and Run (Windows PowerShell)
```powershell
cd 2026-12-31
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env    # add your Groq key
streamlit run app.py
```

## Sample Documents
| File | What it tests |
|---|---|
| `sample_docs/library_rules.txt` | TXT reading |
| `sample_docs/sports_day.pdf` | PDF text extraction |
| `sample_docs/blank_scan.pdf` | PDF with no text |
| `sample_docs/empty.txt` | Empty file |
| `sample_docs/damaged.pdf` | Unreadable file |

## Sample Prompts and Responses
| Document | Prompt | Response |
|---|---|---|
| library_rules.txt | How many books can I borrow? | A member can borrow 3 books at a time. |
| library_rules.txt | Summarize the uploaded document in 5 short points. | Five points: opening hours, 3-book limit, 14-day period, Rs 5 late fee, lost books and silence |
| sports_day.pdf | Where do I report and at what time? | You should report at 8:00 AM at City Stadium, Gate 2. |
| sports_day.pdf | What is the entry fee? | This information is not available in the document. |
| none | What is 64 divided by 8? | Used the calculator tool and answered 8 |

### File handling
| File | Message |
|---|---|
| `blank_scan.pdf` | No text found. A scanned PDF needs OCR, which this app does not do. |
| `empty.txt` | The file is empty. |
| `damaged.pdf` | The file could not be read. It may be damaged or password protected. |
| `photo.jpg` (notebook test) | Unsupported file. Upload a PDF or TXT file. |

## Observations
- Text was extracted from both the TXT file (258 characters) and the PDF (245 characters).
- The model answered from the document and did not make up an entry fee.
- In a notebook test, a 25,024-character text was cut to 12,000, so a code placed at the end was not sent to the model.
- Bad files showed a message instead of crashing the app.
- The calculator tool works in normal chat.

## Limitations
- Scanned PDFs are not read, because there is no OCR. In a PDF that mixes text and scanned pages, the scanned pages are skipped without a warning.
- Anything after the first 12,000 characters is not seen by the model.

## Screenshots
### TXT upload and extracted content
![TXT upload](screenshots/Screenshot%20%28680%29.png)

### Question from the document
![Question](screenshots/Screenshot%20%28681%29.png)

### Summary
![Summary](screenshots/Screenshot%20%28682%29.png)

### PDF upload and extracted content
![PDF upload](screenshots/Screenshot%20%28683%29.png)

### Answer and unavailable information
![PDF questions](screenshots/Screenshot%20%28684%29.png)

### Scanned PDF message
![Scanned PDF](screenshots/Screenshot%20%28685%29.png)

### Existing tool feature
![Calculator](screenshots/Screenshot%20%28686%29.png)