import os
import json


class Evaluator:
    def __init__(self, prompt_path: str):
        # No API needed - using mock evaluation
        pass

    def evaluate(self, qa_pairs: list) -> str:
        """
        Input: [{'question': '...', 'answer': '...'}, ...]
        Output: JSON scores + justification (mock evaluation)
        """
        # Analyze answers based on length and keywords
        total_length = sum(len(qa.get('answer', '')) for qa in qa_pairs)
        avg_length = total_length / len(qa_pairs) if qa_pairs else 0
        
        # Score based on answer length and completeness
        if avg_length > 200:
            score = 8
            comment = "Candidate provided detailed and comprehensive answers demonstrating strong technical knowledge."
        elif avg_length > 100:
            score = 6
            comment = "Candidate provided adequate answers with reasonable technical understanding."
        elif avg_length > 50:
            score = 4
            comment = "Candidate provided brief answers. More detail would be helpful to assess technical depth."
        else:
            score = 2
            comment = "Candidate provided very brief answers. Technical knowledge assessment is limited."
        
        # Check for technical keywords
        tech_keywords = ['python', 'code', 'algorithm', 'function', 'class', 'api', 'database', 'framework', 'library']
        answer_text = ' '.join(qa.get('answer', '').lower() for qa in qa_pairs)
        keyword_count = sum(1 for keyword in tech_keywords if keyword in answer_text)
        
        if keyword_count > 5:
            score = min(score + 1, 10)
        elif keyword_count < 2:
            score = max(score - 1, 1)
        
        result = {
            "score": score,
            "comment": comment
        }
        
        return json.dumps(result, indent=2)

