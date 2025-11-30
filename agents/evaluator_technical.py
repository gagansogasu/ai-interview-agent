import os
from openai import OpenAI


class Evaluator:
    def __init__(self, prompt_path: str):
        self.client = OpenAI()
        self.prompt = open(prompt_path, "r").read()

    def evaluate(self, qa_pairs: list) -> str:
        """
        Input: [{'question': '...', 'answer': '...'}, ...]
        Output: JSON scores + justification
        """
        user_prompt = f"Q/A: {qa_pairs}"

        resp = self.client.chat.completions.create(
            model="gpt-4.1",
            messages=[
                {"role": "system", "content": self.prompt},
                {"role": "user", "content": user_prompt},
            ],
        )

        return resp.choices[0].message.content

