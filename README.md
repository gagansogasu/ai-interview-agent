# AI Interview Agent

## Overview
An AI-powered interview panel system that analyzes job descriptions, generates structured interview questions, conducts chat-based interviews, and produces evaluation reports for HR teams.

## Features
- JD analysis
- Interview planning
- Candidate interview UI
- Multi-agent evaluation
- HR report viewer

## Project Structure
```
/project-root
  /agents
    jd_analyzer.py
    interview_planner.py
    interviewer.py
    evaluator_technical.py
    evaluator_communication.py
    evaluator_culture.py
  /prompts
    jd_analyzer_prompt.txt
    interview_planner_prompt.txt
    technical_eval_prompt.txt
    communication_eval_prompt.txt
    culture_eval_prompt.txt
  /storage
    storage.py
  /ui
    app.py
  SPEC.md
  README.md
  requirements.txt
```

## Setup Instructions
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Configure environment variables:
   - Create a `.env` file in the project root
   - Add your API keys (e.g., `OPENAI_API_KEY=your_key_here`)

## Future Work
- Voice interview
- Multi-language support
- ATS integration

## Deployment

### Option 1: Streamlit Community Cloud
1. Push this project to a public GitHub repository.
2. Go to Streamlit Community Cloud.
3. Create a new app and select this repo.
4. Set the main file path to `ui/app.py`.
5. Add your environment variables (e.g., `OPENAI_API_KEY`) in the app settings.
6. Deploy and use the generated public URL as your demo link.

### Option 2: Local Run
```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
streamlit run ui/app.py
```

## Architecture Diagram (text-based)

AI System Flow:  
JD → JD Analyzer Agent → Parsed Skills/Competencies → Interview Planner Agent →  
Question Set → Candidate Interview UI → Q/A Pairs →  
Technical Evaluator + Communication Evaluator + Culture Evaluator →  
Scored Dimensions → Report Generator → Final Recommendation →  
Storage Layer → HR Dashboard

```mermaid
flowchart LR
    JD[Job Description] --> JDAnalyzer[JD Analyzer Agent]
    JDAnalyzer --> Skills[Parsed Skills & Competencies]
    Skills --> Planner[Interview Planner Agent]
    Planner --> Questions[Question Set]
    Questions --> UI[Candidate Interview UI]
    UI --> QA[Q/A Pairs]
    QA --> Tech[Technical Evaluator]
    QA --> Comm[Communication Evaluator]
    QA --> Cult[Culture Evaluator]
    Tech --> Scores[Scored Dimensions]
    Comm --> Scores
    Cult --> Scores
    Scores --> Report[Report Generator]
    Report --> FinalRec[Final Recommendation]
    FinalRec --> Storage[Storage Layer]
    Storage --> HRDashboard[HR Dashboard]
```

## Pitch Script
- Introduce JD upload: select sample role, analyze JD, auto-generate interview plan.
- Switch to candidate tab: show chat-like Q&A, submit answers, watch evaluation pipeline run.
- Jump to HR reports: highlight dashboard metrics, drill into an interview, download text report.
- Close with deployment story: Streamlit cloud demo link, extensibility for more roles and voice support.

