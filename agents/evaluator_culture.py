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
        # Analyze culture fit based on answer content
        answer_text = ' '.join(qa.get('answer', '').lower() for qa in qa_pairs)
        
        # Look for positive culture indicators
        positive_indicators = ['team', 'collaborate', 'learn', 'growth', 'positive', 'help', 'support', 'motivated', 'passionate']
        negative_indicators = ['hate', 'dislike', 'boring', 'quit', 'leave']
        
        positive_count = sum(1 for indicator in positive_indicators if indicator in answer_text)
        negative_count = sum(1 for indicator in negative_indicators if indicator in answer_text)
        
        # Base score
        score = 7
        
        if positive_count > 3 and negative_count == 0:
            score = 9
            comment = "Excellent culture fit. Candidate demonstrates strong alignment with team values and positive attitude."
        elif positive_count > 1:
            score = 7
            comment = "Good culture fit. Candidate shows alignment with team values and collaborative mindset."
        elif negative_count > 0:
            score = 4
            comment = "Potential culture fit concerns. Some responses may indicate misalignment with team values."
        else:
            score = 6
            comment = "Adequate culture fit. More information would be helpful to assess alignment."
        
        result = {
            "score": score,
            "comment": comment
        }
        
        return json.dumps(result, indent=2)

