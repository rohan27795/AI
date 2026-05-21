"""AI-powered question generation for interviews."""
from openai import OpenAI
from typing import List, Dict, Any

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

class QuestionGenerator:
    def __init__(self, job_description: str, resume_text: str):
        self.job_context = job_description
        self.candidate_context = resume_text
        self.prompt = f"Generate an interview question relevant to the candidate's background in {self.candidate_context} for the role described in {self.job_context}"

    def generate_question(self, num_questions: int = 1) -> List[Dict[str, Any]]:
        """Generate N context-aware interview questions."""
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are an expert hiring manager creating behavioral and technical interview questions."
                },
                {"role": "user", "content": self.prompt}
            ]
        )
        return [{
            "question_id": f"q_{i}",
            "question": item.choices[0].message.content,
            "category": self._classify_question_type(item.choices[0].message.content)
        } for i, item in enumerate(response.choices)]

    def _classify_question_type(self, question: str) -> str:
        """Classify question into technical/behavioral."""
        # Simple heuristic based on keywords
        if any(keyword in question.lower() for keyword in ['technical', 'code', 'algorithm']):
            return 'technical'
        return 'behavioral'