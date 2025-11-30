import os
from openai import OpenAI


class JDAnalyzer:
    def __init__(self, prompt_path: str):
        self.client = OpenAI()
        self.prompt = open(prompt_path, "r").read()

    def analyze(self, jd_text: str) -> dict:
        """
        Takes job description text and returns:
        - role_title
        - skills
        - competencies
        - seniority
        """
        full_prompt = f"{self.prompt}\n\nJD:\n{jd_text}"

        resp = self.client.chat.completions.create(
            model="gpt-4.1",
            messages=[
                {"role": "system", "content": self.prompt},
                {"role": "user", "content": jd_text},
            ],
            temperature=0.3,
        )

        result = resp.choices[0].message.content
        return result

