import ollama

class OllamaProvider:
    """
    A class to interact with the Ollama API.
    """

    def __init__(self, model_name="llama2", host=None):
        """
        Initializes the OllamaProvider.

        Args:
            model_name (str): The name of the Ollama model to use.
            host (str, optional): The URL of the Ollama server. Defaults to None (local).
        """
        self.model_name = model_name
        self.host = host

    def generate_content(self, prompt):
        """
        Generates content using the Ollama model.

        Args:
            prompt (str): The prompt to send to the model.

        Returns:
            str: The generated content.
        """
        try:
            if self.host:
                client = ollama.Client(host=self.host)
                response = client.chat(model=self.model_name, messages=[
                    {
                        'role': 'user',
                        'content': prompt,
                    },
                ])
            else:
                response = ollama.chat(model=self.model_name, messages=[
                    {
                        'role': 'user',
                        'content': prompt,
                    },
                ])
            return response['message']['content']
        except Exception as e:
            print(f"Error generating content with Ollama: {e}")
            return None
