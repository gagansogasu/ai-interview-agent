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
        # Analyze communication based on answer structure and clarity
        total_length = sum(len(qa.get('answer', '')) for qa in qa_pairs)
        avg_length = total_length / len(qa_pairs) if qa_pairs else 0
        
        # Score based on answer quality indicators
        score = 7  # Default good score
        
        # Check for good communication indicators
        good_indicators = ['because', 'example', 'for instance', 'specifically', 'in my experience']
        answer_text = ' '.join(qa.get('answer', '').lower() for qa in qa_pairs)
        indicator_count = sum(1 for indicator in good_indicators if indicator in answer_text)
        
        if avg_length > 150 and indicator_count > 2:
            score = 9
            comment = "Excellent communication skills. Answers are clear, structured, and well-explained with examples."
        elif avg_length > 100:
            score = 7
            comment = "Good communication skills. Answers are clear and reasonably detailed."
        elif avg_length > 50:
            score = 5
            comment = "Adequate communication. Answers could be more detailed and structured."
        else:
            score = 3
            comment = "Communication needs improvement. Answers are too brief and lack detail."
        
        result = {
            "score": score,
            "comment": comment
        }
        
        return json.dumps(result, indent=2)

