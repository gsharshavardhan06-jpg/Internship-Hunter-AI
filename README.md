
# 🎯 Internship Hunter AI

An AI-powered internship discovery and career development
platform designed to help students discover opportunities,
improve their technical skills, prepare for interviews,
and manage internship applications.

## 🚀 Project Overview

Internship Hunter AI combines Generative AI, LangGraph
workflow orchestration, real-world APIs, and database
management into a unified career assistance platform.

## ✨ Key Features

| Module | Description |
|---|---|
| Dashboard | Dynamic internship and application statistics |
| Internship Hunter | Discover live internships using Greenhouse API |
| Resume Analyzer | AI-powered PDF resume analysis |
| AI Job Matching | Compare candidate skills with job requirements |
| Skill Gap Analysis | Generate personalized learning roadmaps |
| Interview Coach | AI mock interviews and answer evaluation |
| Resume Optimization | Generate internship-specific resumes |
| Cover Letter Generator | Generate personalized cover letters |
| Application Tracker | Store and manage internship applications |
| GitHub Intelligence | Analyze public GitHub repository metadata |
| Scam Risk Detector | Identify potential internship fraud indicators |
| AI Career Workflow | Coordinate multiple agents using LangGraph |
| AI Career Assistant | Provide AI-powered career guidance |

## 🛠️ Technology Stack

- Python 3.12
- Streamlit
- Google Gemini AI
- LangGraph
- LangChain Core
- SQLite
- Greenhouse API
- GitHub REST API
- PyMuPDF
- Pandas
- BeautifulSoup
- Python Dotenv

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[Career Agents]
    B --> D[External APIs]
    B --> E[SQLite Database]
    C --> F[Gemini AI]
    C --> G[LangGraph Workflow]
    D --> H[Greenhouse API]
    D --> I[GitHub API]
    G --> J[Resume Analysis]
    J --> K[Job Matching]
    K --> L{Missing Skills?}
    L -->|Yes| M[Skill Gap Roadmap]
    L -->|No| N[Complete Report]
    M --> N
```

## 📂 Project Structure

```text
Internship-Hunter-AI/
├── app.py
├── agents/
│   ├── hunter_agent.py
│   ├── resume_agent.py
│   ├── matching_agent.py
│   ├── skill_gap_agent.py
│   ├── interview_agent.py
│   ├── career_writer_agent.py
│   ├── github_agent.py
│   ├── scam_detector_agent.py
│   └── supervisor.py
├── services/
│   ├── gemini_service.py
│   ├── internship_api.py
│   ├── github_api.py
│   └── database.py
├── utils/
│   ├── pdf_parser.py
│   └── scoring.py
├── assets/
├── tests/
├── test_workflow.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/gsharshavardhan06-jpg/Internship-Hunter-AI.git
cd Internship-Hunter-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

## 🧠 LangGraph Workflow

The career workflow coordinates specialized agents:

1. Resume Analysis
2. Job Matching
3. Conditional Routing
4. Skill Gap Analysis
5. Career Report Generation

## 🔐 Security and Privacy

- API keys are managed through environment variables.
- Sensitive files are excluded using `.gitignore`.
- Resume information is processed through Gemini with consent.
- SQLite storage is intended for local single-user usage.
- Users should remove sensitive information before AI processing.

## ⚠️ Current Limitations

- Internship discovery is limited to supported company boards.
- AI-generated recommendations may contain inaccuracies.
- GitHub analysis is based on repository metadata.
- Scam detection uses heuristic rules and AI analysis.
- Resume parsing supports text-based PDF documents.
- Multi-user authentication is not implemented.
- Local SQLite storage is not suitable for shared public accounts.

## 🔮 Future Enhancements

- User authentication and isolated application records
- Cloud database integration
- Internship notifications
- Additional internship data sources
- Professional PDF resume generation
- GitHub source-code analysis
- Advanced internship recommendation engine
- Automated testing and CI/CD

## 🎓 Learning Outcomes

This project demonstrates practical knowledge of:

- Generative AI application development
- LangGraph agent orchestration
- REST API integration
- Prompt engineering
- Database management
- Python programming
- Streamlit application development
- Conditional workflow routing
- Git and GitHub

## 👨‍💻 Developer

**Harshavardhan G S**

Artificial Intelligence and Machine Learning
Engineering Student

GitHub:
https://github.com/gsharshavardhan06-jpg

## 📌 Project Status

Version 1.0 — Development and testing completed
for selected modules. Deployment preparation in progress.

## Disclaimer

This project is developed for educational and career
assistance purposes. AI-generated content and internship
offers should be independently verified.
