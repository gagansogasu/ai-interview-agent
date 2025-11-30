import os
import json


class InterviewPlanner:
    def __init__(self, prompt_path: str):
        # No API needed - using default questions
        pass

    def generate_plan(self, competencies: list) -> str:
        """
        Input: ['Python', 'OOP', 'APIs']
        Output: JSON list of questions with type + difficulty
        """
        # Default question templates based on competencies
        questions = []
        
        # Technical questions
        tech_questions = {
            "Python": [
                {"question": "Explain the difference between lists and tuples in Python. When would you use each?", "type": "technical", "difficulty": "medium"},
                {"question": "What are Python decorators? Can you provide an example of how you've used them?", "type": "technical", "difficulty": "medium"},
                {"question": "How does Python handle memory management? Explain garbage collection.", "type": "technical", "difficulty": "hard"}
            ],
            "JavaScript": [
                {"question": "Explain the difference between var, let, and const in JavaScript.", "type": "technical", "difficulty": "easy"},
                {"question": "What are closures in JavaScript? Provide an example.", "type": "technical", "difficulty": "medium"},
                {"question": "Explain the event loop in JavaScript and how asynchronous code works.", "type": "technical", "difficulty": "hard"}
            ],
            "Java": [
                {"question": "Explain the difference between abstract classes and interfaces in Java.", "type": "technical", "difficulty": "medium"},
                {"question": "What is the difference between == and .equals() in Java?", "type": "technical", "difficulty": "easy"},
                {"question": "Explain multithreading in Java and how you would handle thread safety.", "type": "technical", "difficulty": "hard"}
            ],
            "React": [
                {"question": "Explain the difference between functional and class components in React.", "type": "technical", "difficulty": "easy"},
                {"question": "What are React hooks? Explain useState and useEffect.", "type": "technical", "difficulty": "medium"},
                {"question": "How does React's virtual DOM work? What are the performance benefits?", "type": "technical", "difficulty": "hard"}
            ]
        }
        
        # Add questions based on competencies
        for comp in competencies[:3]:  # Top 3 competencies
            for skill, qs in tech_questions.items():
                if skill.lower() in str(comp).lower():
                    questions.extend(qs[:2])  # Add 2 questions per matching skill
                    break
        
        # If no specific questions found, use generic technical questions
        if not questions:
            questions = [
                {"question": "Describe a challenging technical problem you've solved. What was your approach?", "type": "technical", "difficulty": "medium"},
                {"question": "How do you stay updated with the latest technologies and best practices?", "type": "technical", "difficulty": "easy"},
                {"question": "Explain a time when you had to debug a complex issue. What was your debugging process?", "type": "technical", "difficulty": "medium"}
            ]
        
        # Add behavioral questions
        questions.extend([
            {"question": "Tell me about a time when you had to work under pressure to meet a deadline.", "type": "behavioral", "difficulty": "medium"},
            {"question": "Describe a situation where you had to collaborate with a difficult team member.", "type": "behavioral", "difficulty": "medium"},
            {"question": "What motivates you in your work?", "type": "behavioral", "difficulty": "easy"}
        ])
        
        # Limit to 6-8 questions
        questions = questions[:8]
        
        return json.dumps(questions, indent=2)

