from gemini_provider import GeminiProvider
from rich.console import Console
from rich.markdown import Markdown

class ChatOrchestrator:
    """
    Orchestrates the conversation between the Narrator and the Detective.
    """

    def __init__(self, model1_name, model2_name):
        """
        Initializes the ChatOrchestrator.

        Args:
            model1_name (str): The name of the Gemini model for the Narrator.
            model2_name (str): The name of the Gemini model for the Detective.
        """
        self.narrator = GeminiProvider(model_name=model1_name)
        self.detective = GeminiProvider(model_name=model2_name)
        self.console = Console()
        self.conversation_history = []

    def start_game(self):
        """
        Starts the Black Stories game.
        """
        self.console.print("[bold yellow]Welcome to Black Stories AI![/bold yellow]")
        
        # 1. Narrator generates the story
        story_prompt = "Generate a Black Story, including the story, question, and the full answer."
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
        self._detective_turn(summary_and_question, full_story)

    def _detective_turn(self, story_summary, full_story):
        """
        Manages the Detective's turn to ask questions.

        Args:
            story_summary (str): The summary of the story.
            full_story (str): The full story with the answer.
        """
        while True:
            detective_prompt = f"Based on this summary: '{story_summary}', ask a 'yes' or 'no' question to solve the mystery. If you think you know the answer, start your response with 'The answer is:'"
            question = self.detective.generate_content(detective_prompt)

            if not question:
                self.console.print("[bold red]Error: The Detective failed to ask a question.[/bold red]")
                break

            self.console.print(f"\n[bold]Detective:[/bold] {question}")
            self.conversation_history.append(f"**Detective:** {question}\n")

            if question.lower().startswith("the answer is:"):
                self._narrator_evaluates(question, full_story)
                break
            
            input("\nPress Enter to get the Narrator's answer...")
            self._narrator_turn(question, full_story)

    def _narrator_turn(self, question, full_story):
        """
        Manages the Narrator's turn to answer.

        Args:
            question (str): The Detective's question.
            full_story (str): The full story with the answer.
        """
        narrator_prompt = f"Based on the story '{full_story}', answer the question '{question}' with only 'yes', 'no', or 'not relevant'."
        
        while True:
            answer = self.narrator.generate_content(narrator_prompt)
            if answer and answer.lower().strip() in ["yes", "no", "not relevant"]:
                self.console.print(f"\n[bold]Narrator:[/bold] {answer}")
                self.conversation_history.append(f"**Narrator:** {answer}\n")
                break
            else:
                # Retry if the answer is not valid
                self.console.print("[italic yellow]Narrator is thinking...[/italic yellow]")


    def _narrator_evaluates(self, final_answer, full_story):
        """
        The Narrator evaluates the Detective's final answer.

        Args:
            final_answer (str): The Detective's final answer.
            full_story (str): The full story with the answer.
        """
        evaluation_prompt = f"The detective's final answer is: '{final_answer}'. The true story is: '{full_story}'. Did the detective solve the mystery? Respond with only 'You won!' or 'You lost!'."
        result = self.narrator.generate_content(evaluation_prompt)
        
        self.console.print(f"\n[bold]Narrator:[/bold] {result}")
        self.conversation_history.append(f"**Narrator:** {result}\n")
        self.console.print("\n[bold yellow]Game Over![/bold yellow]")
