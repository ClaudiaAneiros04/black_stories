from gemini_provider import GeminiProvider
from ollama_provider import OllamaProvider
from rich.console import Console
from rich.markdown import Markdown

class ChatOrchestrator:
    """
    Orchestrates the conversation between the Narrator and the Detective.
    """

    def __init__(self, provider1, model1_name, provider2, model2_name, ollama_host=None):
        """
        Initializes the ChatOrchestrator.
        """
        self.ollama_host = ollama_host
        self.narrator = self._get_provider(provider1, model1_name)
        self.detective = self._get_provider(provider2, model2_name)
        self.console = Console()
        self.conversation_history = []
        self.narrator_prompt = self._load_prompt("prompts/narrator_prompt.md")
        self.detective_prompt = self._load_prompt("prompts/detective_prompt.md")

    def _get_provider(self, provider_name, model_name):
        """
        Returns an instance of the specified provider.
        """
        if provider_name.lower() == 'gemini':
            return GeminiProvider(model_name=model_name)
        elif provider_name.lower() == 'ollama':
            # Ollama host will be passed from main.py
            return OllamaProvider(model_name=model_name, host=self.ollama_host)
        else:
            raise ValueError(f"Unsupported provider: {provider_name}")

    def _load_prompt(self, file_path):
        """
        Loads a prompt from a file.
        """
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def start_game(self):
        """
        Starts the Black Stories game.
        """
        self.console.print("[bold yellow]Welcome to Black Stories AI![/bold yellow]")
        
        # 1. Narrator generates the story
        story_prompt = self.narrator_prompt + "\nPlease generate a Black Story now."
        full_story = self.narrator.generate_content(story_prompt)
        
        if not full_story:
            self.console.print("[bold red]Error: The Narrator failed to generate a story.[/bold red]")
            return

        # Extract summary and question for the detective
        summary_and_question_prompt = f"Extract the summary and the question from the following Black Story, but not the answer:\n\n{full_story}"
        summary_and_question = self.narrator.generate_content(summary_and_question_prompt)

        self.console.print("\n[bold]Narrator:[/bold]")
        self.console.print(Markdown(summary_and_question))
        self.conversation_history.append(f"**Narrator:**\n{summary_and_question}\n")

        # 2. Detective starts asking questions
        self._game_loop(summary_and_question, full_story)

    def _game_loop(self, story_summary, full_story):
        """
        Manages the main game loop of questions and answers.
        """
        while True:
            # Detective's turn
            detective_turn_prompt = self.detective_prompt + f"\nHere is the story summary: '{story_summary}'\nWhat is your next question?"
            question = self.detective.generate_content(detective_turn_prompt)

            if not question:
                self.console.print("[bold red]Error: The Detective failed to ask a question.[/bold red]")
                break

            self.console.print(f"\n[bold]Detective:[/bold] {question}")
            self.conversation_history.append(f"**Detective:** {question}\n")

            if question.lower().strip().startswith("the answer is:"):
                self._narrator_evaluates(question, full_story)
                break
            
            input("\nPress Enter to get the Narrator's answer...")

            # Narrator's turn
            narrator_turn_prompt = self.narrator_prompt + f"\nThe full story is: '{full_story}'\nThe detective's question is: '{question}'\nWhat is your answer?"
            
            while True:
                answer = self.narrator.generate_content(narrator_turn_prompt)
                if answer and answer.lower().strip() in ["yes", "no", "not relevant"]:
                    self.console.print(f"\n[bold]Narrator:[/bold] {answer}")
                    self.conversation_history.append(f"**Narrator:** {answer}\n")
                    break
                else:
                    self.console.print("[italic yellow]Narrator is thinking...[/italic yellow]")

    def _narrator_evaluates(self, final_answer, full_story):
        """
        The Narrator evaluates the Detective's final answer.
        """
        evaluation_prompt = f"The detective's final answer is: '{final_answer}'. The true story is: '{full_story}'. Did the detective solve the mystery? Respond with only 'You won!' or 'You lost!'."
        result = self.narrator.generate_content(evaluation_prompt)
        
        self.console.print(f"\n[bold]Narrator:[/bold] {result}")
        self.conversation_history.append(f"**Narrator:** {result}\n")
        self.console.print("\n[bold yellow]Game Over![/bold yellow]")
