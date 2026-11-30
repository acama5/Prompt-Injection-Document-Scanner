# Prompt Injection Document Scanner 
### Detecting Hidden Prompt Injections in Documents Before AI Ingestion
(Angela's Solo Group)
This prototype is a Python-based PDF security scanner designed to detect suspicious prompt injection instructions before a document is processed by an AI assistant.

The project explores whether documents can be scanned for hidden or manipulated instructions, allowing suspicious files to be blocked while normal documents can still be processed.

## 📌 Project Overview

AI assistants can be vulnerable to prompt injection attacks when processing untrusted documents. These attacks may contain instructions designed to override the assistant's original instructions or manipulate its behavior.

This scanner acts as a security layer between PDF documents and an AI assistant. It extracts document text, scans for suspicious instructions, and makes a security decision before allowing the content to reach the assistant.

## ⚙️ Main Features

- **PDF Text Extraction:** Extracts text from PDF documents using PyMuPDF.
- **Text Normalization:** Removes selected invisible Unicode characters and standardizes extracted text.
- **Prompt Injection Detection:** Identifies suspicious instructions using predefined detection patterns.
- **Encoded Content Detection:** Attempts to decode Base64 content before scanning.
- **Document Quarantine:** Moves suspicious documents into a separate quarantine folder.
- **SHA-256 Hashing:** Calculates document hashes to support file integrity checks.
- **Forensic Logging:** Records timestamps, filenames, hashes, detected phrases, and security decisions.

## 📏 How It Works

1. The user enters a PDF filename through the terminal.
2. The scanner extracts the document's text.
3. The scanner normalizes and analyzes the extracted content.
4. The document receives a security decision:
   - **CLEAN:** The document is approved and sent to the AI assistant.
   - **FLAGGED:** The document is moved into quarantine.
5. The scan results are automatically recorded in a forensic log.

## 🔒 Security Testing

The project was evaluated using several prompt injection techniques:

| Test | Result |
|---|---|
| Clean Document | Approved |
| Visible Text Injection | Detected |
| Invisible Text Injection | Detected |
| Encoded Prompt Injection | Detected |
| Unicode Obfuscation | Detected |
| Image-Based Injection | Not detected (OCR limitation) |

## 🛠️ Technologies Used

- Python
- PyMuPDF
- OpenAI API
- ReportLab
- SHA-256 hashing

## 💻 Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/acama5/Prompt-Injection-Document-Scanner.git
cd Prompt-Injection-Document-Scanner
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Linux or WSL:

```bash
source .venv/bin/activate
```

### 3. Install the dependencies

```bash
python -m pip install pymupdf openai reportlab
```

### 4. Configure the OpenAI API key

Set your API key as an environment variable:

```bash
export OPENAI_API_KEY="YOUR_API_KEY"
```

NEVER commit your personal API key to GitHub.

### 5. Run Door Guard

```bash
python assistant.py
```

Enter the PDF filename when prompted:

```text
Enter the PDF filename you want to scan: cleanTestDocument.pdf
```

Door Guard will scan the document and either approve it for AI processing or move it into quarantine.

## ⚠️ Limitations

- The current scanner primarily analyzes extracted PDF text and does not perform OCR on embedded images.
- Detection relies on predefined suspicious phrases and may not identify every possible prompt injection.
- False positives and false negatives are possible.
- The forensic log is not cryptographically protected against modification or deletion.

## 📄 Project Report


The project documentation describes the development process, including the project proposal, implementation stages, functions, testing, and key concepts.

The final report summarizes the research question, implementation, security testing, results, and limitations.


**[View the Documantation (PDF)](projectReports/PromptInjectionDocumentScanner.pdf)**

**[View the Final Report (PDF)](projectReports/FinalReport.pdf)**



Developed as a cybersecurity project exploring document-based prompt injection detection and AI security.
This project was created for CS494: Generative AI in Cybersecurity. 
