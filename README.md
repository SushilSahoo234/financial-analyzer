# Financial Document Analyzer 

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents.

## Getting Started

### Bugs Found & Fixes Applied
##### 1 – Missing CrewAI Dependency
Fix: Added crewai to requirements.txt
##### 2 - Agent/Task Mismatch
Fix: Corrected task binding
##### 3 - Improper tool return format
Fix: Corrected task binding
##### 4 - function' object has no attribute 'get'
Fix: Ensured tool methods return actual values (strings/dicts) corrected tool usage so functions are called properly validated response types before accessing dictionary methods.
##### 5 - Missing OPENAI_API_KEY
Fix: Created .env file. And changed the OPENAPI to Groq as it is free and we can use it more effortlessly rather then openai or gemini
##### 6 - Agent Not Reading the Document
Fix: Extracted PDF text before running the agent injected document content into task description ensured the financial document string is provided as context to the LLM.
##### 7 - Old version Async Tool Definitions
Fix: Converted all the version to the newer ones to support Python 3.10 versions

## Prompt Engineering Improvements
### Before (Original Prompt)
- Vague
- No structured output
- Non-deterministic

### After (Improved Prompt)
- Clear role definition
- Explicit financial metrics extraction
- JSON structured response
- Guardrails against hallucination

## Setup Instructions
```
git clone
cd financial-document-analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
venv\Scripts\activate
```
#### Make sure to add an .env file in your folder
```
GROQ_API_KEY=your_api_key_here
```

## API documentation
#### Base URL
```
http://127.0.0.1:8000
http://127.0.0.1:8000/docs
```
1. Analyze Financial Document
- Endpoint
```
POST /analyze
```
### Example Request (cURL)
```
curl -X POST "http://127.0.0.1:8000/analyze" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sample.pdf"
```
### Success Response (200 OK)
```
{
  "status": "success",
  "analysis": {
    "financial_metrics": "Extracted key financial numbers",
    "trends": "Revenue and profit trends identified",
    "risks": "List of financial risks",
    "investment_recommendation": "Suggested investment outlook"
  },
  "file_processed": "sample.pdf"
}
```
### Error Response (500 Internal Server Error)
```
{
  "detail": "Error processing financial document: <error_message>"
}
```
2. Verify Financial Document
- Endpoint
```
POST /verify
```
### Example Request (cURL)
```
curl -X POST "http://127.0.0.1:8000/verify" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sample.pdf"
```
### Success Response (200 OK)
```
{
  "is_financial_document": true,
  "reason": "Document contains financial statements such as revenue, expenses, and balance sheet data."
}
```
### Failure Response Example
```
{
  "is_financial_document": false,
  "reason": "Document does not contain financial terminology or structured financial data."
}
```
