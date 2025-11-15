import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class GeminiProvider:
    """
    A class to interact with the Google Gemini API.
    """

    def __init__(self, model_name="gemini-pro"):
        """
        Initializes the GeminiProvider.

        Args:
            model_name (str): The name of the Gemini model to use.
        """
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env file")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)

    def generate_content(self, prompt):
        """
        Generates content using the Gemini model.

        Args:
            prompt (str): The prompt to send to the model.

        Returns:
            str: The generated content.
        """
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"Error generating content: {e}")
            return None
