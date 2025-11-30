import os
from openai import OpenAI


class InterviewPlanner:
    def __init__(self, prompt_path: str):
        self.client = OpenAI()
        self.prompt = open(prompt_path, "r").read()

    def generate_plan(self, competencies: list) -> str:
        """
        Input: ['Python', 'OOP', 'APIs']
        Output: JSON list of questions with type + difficulty
        """
        user_prompt = f"Competencies: {competencies}"

        resp = self.client.chat.completions.create(
            model="gpt-4.1",
            messages=[
                {"role": "system", "content": self.prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.4,
        )

        return resp.choices[0].message.content

