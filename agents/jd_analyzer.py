import os
import json
import re


class JDAnalyzer:
    def __init__(self, prompt_path: str):
        # No API needed - using mock responses
        pass

    def analyze(self, jd_text: str) -> str:
        """
        Takes job description text and returns mock analysis.
        Extracts basic info from JD text.
        """
        # Extract role title (look for common patterns)
        role_title = "Software Developer"
        if "python" in jd_text.lower():
            role_title = "Python Developer"
        elif "frontend" in jd_text.lower() or "react" in jd_text.lower() or "javascript" in jd_text.lower():
            role_title = "Frontend Developer"
        elif "backend" in jd_text.lower():
            role_title = "Backend Developer"
        elif "full stack" in jd_text.lower() or "fullstack" in jd_text.lower():
            role_title = "Full Stack Developer"
        elif "junior" in jd_text.lower():
            role_title = "Junior Developer"
        elif "senior" in jd_text.lower():
            role_title = "Senior Developer"
        
        # Extract skills (common keywords)
        skills = []
        skill_keywords = {
            "python": "Python",
            "javascript": "JavaScript",
            "java": "Java",
            "react": "React",
            "node": "Node.js",
            "sql": "SQL",
            "aws": "AWS",
            "docker": "Docker",
            "kubernetes": "Kubernetes",
            "git": "Git",
            "api": "REST APIs",
            "oop": "Object-Oriented Programming",
            "agile": "Agile",
            "testing": "Testing"
        }
        
        jd_lower = jd_text.lower()
        for keyword, skill in skill_keywords.items():
            if keyword in jd_lower and skill not in skills:
                skills.append(skill)
        
        if not skills:
            skills = ["Problem Solving", "Communication", "Team Collaboration"]
        
        # Determine seniority
        seniority = "Mid-level"
        if "junior" in jd_lower or "entry" in jd_lower:
            seniority = "Junior"
        elif "senior" in jd_lower or "lead" in jd_lower:
            seniority = "Senior"
        elif "intern" in jd_lower:
            seniority = "Intern"
        
        # Create competencies from skills
        competencies = skills[:5]  # Top 5 skills as competencies
        
        # Return JSON string
        result = {
            "role_title": role_title,
            "skills": skills,
            "competencies": competencies,
            "seniority": seniority
        }
        
        return json.dumps(result, indent=2)

