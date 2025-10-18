import os
import google.generativeai as genai
from typing import Optional


class GrowthMapGenerator:
    def __init__(self, api_key: str):
        """Initialize the growth map generator with Gemini API key."""
        if not api_key:
            raise ValueError("Gemini API key is required")
        self.api_key = api_key
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5')

    def generate_map(self, resume_text: str) -> str:
        """
        Generate a career growth map based on resume text.
        """
        try:
            prompt = f"""
            Create a detailed career growth map based on this resume:

            {resume_text}

            The map should include:
            1. Current position and skills
            2. Short-term growth opportunities (1-2 years)
            3. Mid-term career paths (3-5 years)
            4. Long-term career goals (5+ years)
            5. Required skills and certifications for each stage
            6. Potential roles and responsibilities

            Format the response as a clear, structured markdown document with sections and bullet points.
            """

            response = self.model.generate_content(prompt)
            return getattr(response, 'text', '')

        except Exception as e:
            return f"Error generating growth map: {str(e)}"
