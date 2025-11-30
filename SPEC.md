# AI Interview Agent – Project Specification

## 1. Problem Statement
An AI-powered interview panel that helps HR teams automatically conduct structured role-specific interviews and generate evaluation reports, so that they can shortlist better candidates faster with less manual effort.

## 2. Target Users & Roles

### HR / Recruiter
- Creates interviews for specific roles.
- Uploads or pastes Job Descriptions (JDs).
- Optionally uploads a candidate resume.
- Generates interview plans.
- Views AI-generated candidate evaluation reports.

### Candidate
- Opens interview link.
- Completes chat-based structured Q&A interview.
- Submits answers for evaluation.

## 3. Scope (Locked for Challenge)

- Text-based chat interview.
- Supports 2 sample roles:
  - Junior Python Developer
  - Frontend Developer
- 6–8 questions per interview:
  - 1–2 icebreakers
  - 3–4 technical
  - 1–2 behavioral/culture-fit
- Evaluation Dimensions:
  - Technical competency
  - Communication & clarity
  - Problem-solving & reasoning
  - Culture fit / teamwork
- Outputs:
  - Scores (0–5)
  - Comments per dimension
  - Final recommendation (Strong Hire / Hire / Borderline / Reject)

## 4. User Journeys

### 4.1 HR Creates an Interview
1. HR selects role.
2. HR uploads/pastes JD.
3. System analyzes JD into skills and competencies.
4. System generates 6–8 interview questions.
5. HR previews questions.
6. System generates unique interview session.

### 4.2 Candidate Takes Interview
1. Candidate enters name, email, role.
2. Starts interview.
3. Answers questions one by one.
4. Submits interview.

### 4.3 HR Reviews Report
1. HR sees completed interviews.
2. Selects candidate.
3. Views:
   - Overall score
   - Scores per dimension
   - Comments
   - Recommendation
   - Q/A transcript

## 5. Must-Have Features

1. JD upload/paste functionality.
2. JD Analyzer extracts:
   - Skills
   - Competency areas
3. Interview Planner generates:
   - Question list
   - Type + difficulty
4. Candidate Interview UI (text Q&A).
5. Evaluation Agents score answers across dimensions.
6. HR Report Viewer.
7. Data storage (JSON/CSV/DB).
8. Deploy the app.

## 6. Nice-to-Have Features

1. PDF report export.
2. Interview dashboard with filters.
3. Google Sheets / Supabase integration.
4. Configurable interview length.
5. Analytics charts.

## 7. Inputs & Outputs

### Inputs
- JD text
- Candidate info (name, email)
- Q/A pairs

### Outputs
- Interview plan (questions)
- Evaluation scores
- Final recommendation
- Full report
- Stored interview record

## 8. Mapping to Challenge Requirements

- Public demo link → via Streamlit/Render
- Git repo with clean structure
- Architecture Diagram
- README with:
  - Overview
  - Setup
  - Tech stack
  - Limitations & future work
- Optional 2–3 min demo video

