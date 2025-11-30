# Architecture Overview – AI Interview Agent

## 1. High-Level Flow

JD → JD Analyzer Agent → Interview Planner Agent → Candidate Interview UI → Evaluation Agents (Technical, Communication, Culture) → Final Report → Storage

## 2. Components

### 2.1 JD Analyzer Agent
- Input: JD text
- Output:
  - Role title
  - Key skills
  - Core competencies
  - Seniority
- Uses: jd_analyzer_prompt.txt

### 2.2 Interview Planner Agent
- Input: extracted competencies
- Output: 6–8 questions with type + difficulty
- Uses: interview_planner_prompt.txt

### 2.3 Candidate Interview Module
- Handles:
  - Interview session creation
  - Presenting questions
  - Collecting answers
  - Storing Q/A
- Implemented in Streamlit UI.

### 2.4 Evaluation Agents
Each evaluator runs independently:

#### Technical Evaluator
- Evaluates correctness, depth.
- Uses technical_eval_prompt.txt

#### Communication Evaluator
- Evaluates clarity, articulation.
- Uses communication_eval_prompt.txt

#### Culture Fit Evaluator
- Evaluates teamwork, attitude.
- Uses culture_eval_prompt.txt

### 2.5 Report Generator
- Combines evaluator outputs
- Computes final recommendation:
  - Strong Hire / Hire / Borderline / Reject
- Outputs markdown/JSON

### 2.6 Storage Layer
- Simple storage for now:
  - interviews.json
- Stores:
  - JD
  - Candidate info
  - Q/A pairs
  - Evaluation
  - Timestamp

## 3. File Overview
/agents
jd_analyzer.py
interview_planner.py
interviewer.py
evaluator_technical.py
evaluator_communication.py
evaluator_culture.py

/prompts
/storage
/ui/app.py
## 4. Data Flow Diagram (text version)

1. HR uploads JD  
2. → jd_analyzer → structured JD summary  
3. → interview_planner → question set  
4. → interviewer module → collects answers  
5. → evaluators → multidimensional scoring  
6. → report generator → final result  
7. → storage → persist results  

## 5. Technologies Used
- Python
- Streamlit
- LangChain (or OpenAI API directly)
- ChromaDB (optional)
- JSON storage

This file will be referenced in README & demo.

