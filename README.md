# AI Browser Agent

An autonomous AI-powered browser agent that uses Gemini, Browser-Use, and Playwright to navigate websites, perform searches, interact with web pages, and extract structured information.

## Features

* Autonomous website navigation
* AI-driven task planning using Gemini
* Browser automation using Playwright
* Internship and job search automation
* Information extraction from websites
* CSV export support
* Multi-step workflow execution
* Extensible architecture for research and automation tasks

## Tech Stack

* Python
* Gemini 2.5 Flash
* Browser-Use
* Playwright
* FastAPI (planned)
* ChromaDB (planned)

---

## Project Structure

```text
ai-browser-agent/
│
├── internship_agent.py
├── browser_agent.py
├── companies.py
├── csv_utils.py
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone Repository

```bash
git clone <https://github.com/radhitadepalli/AI-Browser-Agent>
cd ai-browser-agent
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install browser-use
pip install playwright
pip install google-genai
pip install python-dotenv
```

### 4. Install Playwright Browsers

```bash
playwright install
```

---

## Gemini API Setup

Create a Gemini API key from Google AI Studio.

https://aistudio.google.com/app/apikey

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Running the Browser Agent

Run:

```bash
python browser_agent.py
```

Example task:

```python
task = """
Open google.com.
Search for Siemens internships.
Tell me the first 5 results.
"""
```

The agent will:

1. Open a browser
2. Navigate to Google
3. Search for the query
4. Analyze results
5. Return extracted information

---

## Running the Internship Research Agent

Run:

```bash
python internship_agent.py
```

The agent will:

1. Open a company careers website
2. Search for internships
3. Extract internship information
4. Save results to CSV

---

## Example Use Cases

### Internship Research

```text
Find internships at Siemens.
```

### Company Research

```text
Search a company's career portal and summarize opportunities.
```

### Automated Information Extraction

```text
Navigate a website and extract structured information.
```

---

## Current Status

### Implemented

* Browser automation
* Gemini integration
* Autonomous navigation
* Multi-step reasoning
* Internship search workflows

### Planned

* Multi-company search
* ChromaDB memory
* FastAPI endpoints
* Streamlit dashboard
* Report generation
* CSV export improvements

---

## Architecture

```text
User Task
    ↓
Gemini
    ↓
Browser-Use Agent
    ↓
Playwright
    ↓
Website Interaction
    ↓
Information Extraction
    ↓
CSV / Reports
```

---

## Author

Radhi T V J

Built as a learning project to explore autonomous AI agents, browser automation, and workflow automation using modern LLM-powered systems.
