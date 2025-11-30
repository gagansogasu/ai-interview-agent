import sys
import os
# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Load environment variables from .env file
from dotenv import load_dotenv, find_dotenv

# Try to find .env file, starting from project root
env_path = os.path.join(project_root, ".env")
if os.path.exists(env_path):
    load_dotenv(env_path, override=True)
else:
    # Fallback: try to find .env file automatically
    env_file = find_dotenv()
    if env_file:
        load_dotenv(env_file, override=True)
    else:
        # Last resort: try loading from project root without checking
        load_dotenv(os.path.join(project_root, ".env"), override=True)

# Fallback: If still not loaded, try reading .env file directly
if not os.environ.get("GEMINI_API_KEY") and os.path.exists(env_path):
    with open(env_path, "r") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ[key.strip()] = value.strip()

import streamlit as st
from agents.jd_analyzer import JDAnalyzer
from agents.interview_planner import InterviewPlanner
from agents.evaluator_technical import Evaluator as TechEval
from agents.evaluator_communication import Evaluator as CommEval
from agents.evaluator_culture import Evaluator as CultEval
from agents.report_generator import ReportGenerator
from storage.storage import Storage
import json
import uuid


def build_report_text(rec: dict) -> str:
    """Builds a plain-text report for one interview."""
    lines = []
    lines.append("AI Interview Agent – Candidate Report")
    lines.append("=" * 40)
    lines.append(f"Candidate: {rec.get('candidate', '')}")
    lines.append(f"Email: {rec.get('email', '')}")
    lines.append("")

    jd_summary = rec.get("jd_summary")
    if jd_summary:
        lines.append("Job Description Summary:")
        lines.append(str(jd_summary))
        lines.append("")

    ev = rec.get("evaluation")
    if ev:
        lines.append("Scores:")
        lines.append(f"  Technical: {ev['technical'].get('score', 0)}")
        lines.append(f"  Communication: {ev['communication'].get('score', 0)}")
        lines.append(f"  Culture Fit: {ev['culture'].get('score', 0)}")
        lines.append(f"  Overall: {ev.get('overall_score', 0):.2f}")
        lines.append(f"Recommendation: {ev.get('recommendation', '')}")
        lines.append("")

        lines.append("Comments:")
        lines.append(f"  Technical: {ev['technical'].get('comment', '')}")
        lines.append(f"  Communication: {ev['communication'].get('comment', '')}")
        lines.append(f"  Culture Fit: {ev['culture'].get('comment', '')}")
        lines.append("")

    if "answers" in rec:
        lines.append("Interview Q/A:")
        for qa in rec["answers"]:
            lines.append(f"Q: {qa.get('question', '')}")
            lines.append(f"A: {qa.get('answer', '')}")
            lines.append("")

    return "\n".join(lines)


def get_agents():
    """Lazy initialization of agents - now using mock/default responses, no API needed."""
    try:
        prompts_dir = os.path.join(project_root, "prompts")
        return {
            "jd_agent": JDAnalyzer(os.path.join(prompts_dir, "jd_analyzer_prompt.txt")),
            "planner": InterviewPlanner(os.path.join(prompts_dir, "interview_planner_prompt.txt")),
            "tech_eval": TechEval(os.path.join(prompts_dir, "technical_eval_prompt.txt")),
            "comm_eval": CommEval(os.path.join(prompts_dir, "communication_eval_prompt.txt")),
            "cult_eval": CultEval(os.path.join(prompts_dir, "culture_eval_prompt.txt")),
            "reporter": ReportGenerator(),
            "store": Storage(),
        }
    except Exception as e:
        # If initialization fails, return None instead of crashing
        return None


# Initialize storage (doesn't require API key)
store = Storage()

st.set_page_config(page_title="AI Interview Agent", layout="wide")

# SESSION STATE VARS
if "questions" not in st.session_state:
    st.session_state.questions = []
if "answers" not in st.session_state:
    st.session_state.answers = []
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
if "jd_summary" not in st.session_state:
    st.session_state.jd_summary = None
if "interview_ready" not in st.session_state:
    st.session_state.interview_ready = False

st.title("AI Interview Agent")

tab_hr_create, tab_candidate, tab_reports = st.tabs(
    ["HR – Create Interview", "Candidate – Interview", "HR – View Reports"]
)


# ------------------------------
# HR CREATES INTERVIEW
# ------------------------------
with tab_hr_create:
    st.header("Upload / Paste JD to Generate Interview")

    sample_role = st.selectbox(
        "Select Sample Role",
        ["None", "Junior Python Developer", "Frontend Developer"],
        index=0,
    )

    if sample_role == "Junior Python Developer":
        sample_path = os.path.join(project_root, "sample_jds", "junior_python_developer.txt")
        with open(sample_path, "r") as f:
            st.session_state.sample_jd_text = f.read()
    elif sample_role == "Frontend Developer":
        sample_path = os.path.join(project_root, "sample_jds", "frontend_developer.txt")
        with open(sample_path, "r") as f:
            st.session_state.sample_jd_text = f.read()
    else:
        st.session_state.sample_jd_text = ""

    jd_text = st.text_area("Paste Job Description", value=st.session_state.sample_jd_text)

    if st.button("Analyze JD"):
        agents = get_agents()
        if agents is None:
            st.error("Failed to initialize agents. Please check the application.")
        else:
            try:
                with st.spinner("Analyzing JD..."):
                    summary = agents["jd_agent"].analyze(jd_text)
                    st.session_state.jd_summary = summary
                st.success("JD Analyzed!")
                st.subheader("JD Summary")
                st.json(summary)
            except Exception as e:
                st.error(f"Error: {str(e)}")

    if st.session_state.jd_summary:
        if st.button("Generate Interview Plan"):
            agents = get_agents()
            if agents is None:
                st.error("Failed to initialize agents. Please check the application.")
            else:
                try:
                    jd_json = json.loads(st.session_state.jd_summary)
                    competencies = jd_json.get("competencies", [])

                    with st.spinner("Creating interview plan..."):
                        plan = agents["planner"].generate_plan(competencies)
                        st.session_state.questions = json.loads(plan)
                        st.session_state.interview_ready = True

                    st.success("Interview Plan Generated!")
                    st.subheader("Generated Questions")
                    st.json(st.session_state.questions)
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    if st.button("Reset Interview Setup"):
        st.session_state.questions = []
        st.session_state.answers = []
        st.session_state.current_q = 0
        st.session_state.jd_summary = None
        st.session_state.interview_ready = False
        st.success("Interview setup cleared.")


with tab_candidate:
    st.header("Candidate Interview")

    name = st.text_input("Full Name")
    email = st.text_input("Email")

    if not st.session_state.interview_ready:
        st.warning("HR has not created interview questions yet.")
    else:
        questions = st.session_state.questions
        idx = st.session_state.current_q

        if idx < len(questions):
            st.subheader(f"Question {idx+1}")
            st.write(questions[idx]["question"])
            ans = st.text_area("Your Answer")

            if st.button("Submit Answer"):
                st.session_state.answers.append({"question": questions[idx]["question"], "answer": ans})
                st.session_state.current_q += 1
                st.experimental_rerun()

        else:
            st.success("Interview Completed! Submitting for evaluation...")

            agents = get_agents()
            if agents is None:
                st.error("Failed to initialize agents. Please check the application.")
                st.stop()
            else:
                try:
                    record = {
                        "candidate": name,
                        "email": email,
                        "jd_summary": st.session_state.jd_summary,
                        "questions": st.session_state.questions,
                        "answers": st.session_state.answers,
                    }

                    tech_out = agents["tech_eval"].evaluate(st.session_state.answers)
                    comm_out = agents["comm_eval"].evaluate(st.session_state.answers)
                    cult_out = agents["cult_eval"].evaluate(st.session_state.answers)

                    report = agents["reporter"].combine(
                        json.loads(tech_out),
                        json.loads(comm_out),
                        json.loads(cult_out),
                    )

                    record["evaluation"] = report
                    record["interview_id"] = str(uuid.uuid4())
                    store.save_interview(record)

                    # reset for next interview
                    st.session_state.current_q = 0
                    st.session_state.answers = []

                    st.subheader("Your Interview Has Been Submitted!")
                    st.write("Interview ID:", record["interview_id"])
                    st.write("HR will now see a complete evaluation report.")
                    st.balloons()
                except Exception as e:
                    st.error(f"Error during evaluation: {str(e)}")


with tab_reports:
    import pandas as pd

    st.header("Interview Reports")

    data = store.load_all()

    if len(data) == 0:
        st.info("No interviews recorded yet.")
    else:
        # ---------- SUMMARY DASHBOARD ----------
        eval_records = [rec for rec in data if "evaluation" in rec]

        if len(eval_records) > 0:
            rows = []
            for rec in eval_records:
                ev = rec["evaluation"]
                rows.append({
                    "candidate": rec.get("candidate"),
                    "email": rec.get("email"),
                    "technical": ev["technical"].get("score", 0),
                    "communication": ev["communication"].get("score", 0),
                    "culture": ev["culture"].get("score", 0),
                    "overall": ev.get("overall_score", 0),
                    "recommendation": ev.get("recommendation", "Unknown"),
                })

            df = pd.DataFrame(rows)

            st.subheader("📈 Overall Summary")
            c1, c2, c3 = st.columns(3)
            c1.metric("Total Interviews", len(df))
            c2.metric("Avg Overall Score", f"{df['overall'].mean():.2f}")
            hire_rate = (df["recommendation"].isin(["Strong Hire", "Hire"]).mean() * 100)
            c3.metric("Hire / Strong Hire %", f"{hire_rate:.0f}%")

            st.markdown("#### Recommendations Breakdown")
            st.bar_chart(df["recommendation"].value_counts())
        else:
            st.info("No completed evaluations yet.")

        st.markdown("---")
        st.markdown("### 📋 Individual Interview Reports")

        # ---------- INDIVIDUAL REPORTS ----------
        for rec in data:
            with st.expander(f"{rec.get('candidate', 'Unknown')} – {rec.get('email', '')}"):
                st.subheader("Raw Record")
                st.json(rec)
                st.write("**Timestamp:**", rec.get("timestamp", "N/A"))

                if "evaluation" in rec:
                    ev = rec["evaluation"]

                    st.markdown("### 📊 Final Scores")
                    st.write(f"**Technical:** {ev['technical']['score']}")
                    st.write(f"**Communication:** {ev['communication']['score']}")
                    st.write(f"**Culture Fit:** {ev['culture']['score']}")
                    st.write(f"**Overall:** {ev.get('overall_score', 0):.2f}")

                    st.markdown("### 🎯 Final Recommendation")
                    st.success(ev["recommendation"])

                    st.markdown("### 📝 Detailed Comments")
                    st.write("**Technical:**")
                    st.write(ev["technical"].get("comment", ""))
                    st.write("**Communication:**")
                    st.write(ev["communication"].get("comment", ""))
                    st.write("**Culture Fit:**")
                    st.write(ev["culture"].get("comment", ""))

                    # Downloadable text report
                    report_text = build_report_text(rec)
                    st.download_button(
                        label="📥 Download Report (.txt)",
                        data=report_text,
                        file_name=f"{rec.get('candidate', 'candidate')}_interview_report.txt",
                        mime="text/plain",
                    )
                else:
                    st.warning("Evaluation not available.")

