# 🔎 AI Research Agent

### Intelligent Research Automation & AI-Powered Report Generation

An intelligent AI-powered research assistant designed to automate the research process, gather information from multiple web sources, evaluate source credibility, verify factual claims, and generate structured research reports.

Built with **Python, LangGraph, Gemini, Tavily, FastAPI, and Angular**, this project explores the development of autonomous AI agents capable of performing multi-step research tasks.

---

## 📸 Screenshots

### Dashboard

<img width="1917" height="907" alt="Screenshot 2026-12-08 152402" src="https://github.com/user-attachments/assets/d273b073-ddf7-42e5-a12b-c2554ced36f9" />

### Generated Research Report

<img width="1907" height="902" alt="Screenshot 2026-12-08 152420" src="https://github.com/user-attachments/assets/d5e6fc2c-bb27-4d1d-81b4-8acc1ae1f52c" />


### Source Credibility & Fact-Checking

<img width="1917" height="907" alt="Screenshot 2026-12-08 152523" src="https://github.com/user-attachments/assets/a0c3d9d5-f97b-4974-ab10-626a6e28a05e" />

---

## 🚀 Project Overview

AI Research Agent is designed to transform a simple research question into a structured and source-backed report.

Instead of manually searching different websites, collecting information, comparing sources, and writing a report, users can submit a topic and let the AI research workflow handle the process.

The system combines Large Language Models (LLMs), web search tools, and an orchestrated agent workflow to perform research through multiple steps.

### Main Objectives

- Automate multi-step web research.
- Generate relevant search queries from a user's topic.
- Collect information from multiple online sources.
- Evaluate source credibility using domain-based indicators.
- Analyze and synthesize retrieved information.
- Identify missing information and perform additional research.
- Verify important factual claims against collected sources.
- Generate structured reports with source citations.
- Export research reports as PDF documents.
- Provide an interactive Angular dashboard.

---

## ✨ Key Features

### 1. AI-Powered Research Planning

The agent analyzes the user's research topic and generates relevant search queries.

It uses an LLM to identify the main research dimensions and organize the research process.

### 2. Automated Web Search

The system uses Tavily to retrieve relevant web information.

Features include:
- Multiple search queries.
- Web content collection.
- Source identification.
- URL tracking.
- Duplicate source filtering.
- Research iteration management.

### 3. Source Credibility Evaluation

Each collected source is evaluated using domain-based indicators.

The evaluation provides:
- Source domain.
- Source category.
- Indicative credibility score.
- Source identification.

The scoring mechanism is heuristic and should not be interpreted as a guarantee of factual accuracy.

### 4. AI-Powered Information Analysis

The agent analyzes the collected information to:
- Extract relevant information.
- Identify important findings.
- Compare information across sources.
- Detect missing information.
- Generate follow-up search queries.

### 5. Fact-Checking

An AI-assisted fact-checking component evaluates important claims using the collected research sources.

Each claim can be classified as:

- **Supported:** Evidence supports the claim.
- **Contradicted:** Available evidence conflicts with the claim.
- **Insufficient Evidence:** Available information is not sufficient to reach a conclusion.

The system associates claims with source identifiers to improve traceability.

### 6. Automatic Citation Management

The generated report references collected sources using identifiers such as `[S1]`, `[S2]`, and `[S3]`.

This allows readers to trace important statements back to their corresponding sources.

### 7. Structured Report Generation

The agent generates organized research reports in Markdown format, including:

- Introduction.
- Research findings.
- Detailed analysis.
- Important observations.
- Conclusion.
- References.

### 8. PDF Export

Users can export generated research reports as PDF documents.

The PDF includes the report content and its references.

### 9. Interactive Web Dashboard

The Angular frontend provides an interface for interacting with the research agent.

It is designed to support:
- Research topic submission.
- Research progress and results.
- Report visualization.
- Source exploration.
- Fact-checking results.
- Research history.
- PDF downloads.

---

## 🏗️ System Architecture

The application follows a modular architecture separating the frontend, API, AI orchestration, research tools, and supporting services.

```text
                  USER
                    |
                    v
          +--------------------+
          |   Angular Frontend |
          |    Research UI     |
          +--------------------+
                    |
                    v
          +--------------------+
          |    FastAPI API     |
          |   REST Endpoints   |
          +--------------------+
                    |
                    v
          +--------------------+
          |   LangGraph Agent  |
          | Research Workflow  |
          +--------------------+
                    |
        +-----------+-----------+
        |           |           |
        v           v           v
    Research    Analysis    Fact-Checking
     Planning   & Synthesis   Component
        |           |           |
        v           v           |
    +---------+     |           |
    | Tavily  |     |           |
    | Search  |     |           |
    +---------+     |           |
        |           |           |
        +-----------+-----------+
                    |
                    v
             Gemini LLM
                    |
                    v
          +--------------------+
          | Structured Report  |
          |    Generation      |
          +--------------------+
                    |
          +---------+----------+
          |                    |
          v                    v
    JSON Storage           PDF Export
```

---

## 🧠 AI Research Workflow

The research process is organized as a multi-step workflow orchestrated with LangGraph.

1. **Request Analysis:** Understand the research topic.
2. **Research Planning:** Generate relevant search queries.
3. **Web Research:** Retrieve information using Tavily.
4. **Source Evaluation:** Calculate indicative credibility scores.
5. **Information Analysis:** Analyze and synthesize the retrieved content.
6. **Information Gap Detection:** Identify missing information.
7. **Iterative Research:** Perform additional searches when necessary.
8. **Fact-Checking:** Evaluate important claims against the available sources.
9. **Report Generation:** Generate a structured report with citations.
10. **Report Storage & Export:** Save the report and provide PDF export.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.10 |
| Frontend | Angular 19, TypeScript, HTML, SCSS |
| Backend | FastAPI |
| AI Model | Google Gemini |
| AI Framework | LangChain |
| Agent Orchestration | LangGraph |
| Web Search | Tavily |
| Data Validation | Pydantic |
| PDF Generation | ReportLab |
| API Communication | REST API |
| Development Tools | VS Code, Git, GitHub |

---

## 📂 Project Structure

```text
AI-Research-Agent/
│
├── backend/
│   ├── main.py
│   ├── agent.py
│   ├── requirements.txt
│   ├── .env
│   │
│   ├── tools/
│   │   └── web_search.py
│   │
│   ├── services/
│   │   ├── source_scoring.py
│   │   ├── fact_checker.py
│   │   ├── pdf_generator.py
│   │   └── report_store.py
│   │
│   └── reports/
│
├── frontend/
│   └── research-dashboard/
│       ├── src/
│       ├── angular.json
│       └── package.json
│
├
│
├── .gitignore
└── README.md
```
---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10+
- Node.js and npm
- Angular CLI
- Google Gemini API Key
- Tavily API Key

### 1. Clone the repository

```bash
git clone https://github.com/MerzoukHafsa/AI-Research-Agent.git

cd AI-Research-Agent
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the backend directory:

```env
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
TAVILY_API_KEY=your_tavily_api_key
```

Never commit your API keys or `.env` file to GitHub.

### 4. Start the Backend

```bash
python -m uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### 5. Frontend Setup

Navigate to the Angular project:

```bash
cd frontend/research-dashboard
```

Install dependencies:

```bash
npm install
```

Start Angular:

```bash
ng serve
```

Frontend URL:

http://localhost:4200

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API availability |
| POST | `/research` | Start a research task |
| GET | `/reports` | Retrieve all saved reports |
| GET | `/reports/{report_id}` | Retrieve a specific report |
| GET | `/reports/{report_id}/pdf` | Export a report as PDF |

### Example Research Request

```json
{
  "topic": "The impact of artificial intelligence on software engineering"
}
```

---

## 🔮 Future Improvements

- Advanced source credibility evaluation.
- Independent web searches for individual factual claims.
- Improved evidence comparison and contradiction detection.
- More advanced multi-agent collaboration.
- Research progress streaming.
- Persistent database integration.
- User authentication and research workspaces.
- Multilingual research reports.
- Advanced PDF formatting and customization.
- Deployment using Docker and cloud infrastructure.

---

## 🔐 Security

- API keys are stored in environment variables.
- Sensitive configuration files are excluded from version control.
- API endpoints are exposed through FastAPI.
- Frontend/backend communication is configured using CORS.

---

## 📚 Documentation & References

- [Google Gemini API](https://ai.google.dev/gemini-api/docs)
- [LangChain Documentation](https://docs.langchain.com/)
- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [Tavily Documentation](https://docs.tavily.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Angular Documentation](https://angular.dev/)
- [ReportLab Documentation](https://docs.reportlab.com/)

---

## 👩‍💻 Author

**Hafsa Merzouk**

Software Engineer | Full Stack Development | Artificial Intelligence

- GitHub: [MerzoukHafsa](https://github.com/MerzoukHafsa)
- LinkedIn: [hafsa-merzouk](https://www.linkedin.com/in/hafsa-merzouk/)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

**AI Research Agent — Turning research questions into structured, evidence-based insights.**
