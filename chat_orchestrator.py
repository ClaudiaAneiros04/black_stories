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
        self.provider1_name = provider1 # Store provider name
        self.provider2_name = provider2 # Store provider name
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
        self.console.print("[bold yellow]¡Bienvenido a Black Stories AI![/bold yellow]")
        
        # 1. Narrator generates the story
        story_prompt = self.narrator_prompt + "\nPor favor, genera una Black Story ahora."
        narrator_full_response = self.narrator.generate_content(story_prompt)
        
        if not narrator_full_response:
            self.console.print("[bold red]Error: El Narrador no ha podido generar una historia.[/bold red]")
            return

        # Extract summary, question, and solution from the narrator's full response
        # Assuming the narrator_full_response contains "Historia:", "Pregunta:", "Solución:"
        story_parts = narrator_full_response.split("Solución:", 1)
        full_story_context = story_parts[0].strip()
        solution = story_parts[1].strip() if len(story_parts) > 1 else "No se encontró la solución."

        summary_and_question_prompt = f"Extrae el resumen y la pregunta clave de la siguiente Black Story, pero no la solución:\n\n{full_story_context}"
        summary_and_question = self.narrator.generate_content(summary_and_question_prompt)

        self.console.print("\n[bold blue]Narrador:[/bold blue]")
        self.console.print(Markdown(summary_and_question))
        self.conversation_history.append(f"**Narrador:**\n{summary_and_question}\n")

        # 2. Detective starts asking questions
        self._game_loop(summary_and_question, solution, full_story_context)

    def _game_loop(self, story_summary, solution, full_story_context):
        """
        Manages the main game loop of questions and answers.
        """
        turn = 0
        while turn < 10:
            turn += 1
            # Detective's turn
            # The detective model gets the full history, but the user only sees the new question
            detective_model_prompt = self.detective_prompt + f"\nAquí está el resumen de la historia: '{story_summary}'\nHistorial de la conversación:\n{''.join(self.conversation_history)}\n¿Cuál es tu siguiente pregunta?"
            question = self.detective.generate_content(detective_model_prompt)

            if not question:
                self.console.print("[bold red]Error: El Detective no ha hecho ninguna pregunta.[/bold red]")
                break

            self.console.print(f"\n[bold green]Detective (Turno {turn}):[/bold green] {question}")
            self.conversation_history.append(f"**Detective:** {question}\n")

            if question.lower().strip().startswith("resuelvo:"):
                self._narrator_evaluates(question, solution, full_story_context)
                return
            
            # Conditional "Press Enter" interaction
            if self.provider1_name.lower() == 'gemini' and self.provider2_name.lower() == 'gemini':
                input("\nPresiona Enter para obtener la respuesta del Narrador...")

            # Narrator's turn
            narrator_turn_prompt = self.narrator_prompt + f"\nLa historia completa es: '{full_story_context}'\nLa pregunta del detective es: '{question}'\n¿Cuál es tu respuesta?"
            
            while True:
                answer = self.narrator.generate_content(narrator_turn_prompt)
                if answer:
                    cleaned_answer = answer.lower().strip()
                    if "sí" in cleaned_answer or "no" in cleaned_answer or "no es relevante" in cleaned_answer:
                        self.console.print(f"\n[bold blue]Narrador:[/bold blue] {answer}")
                        self.conversation_history.append(f"**Narrador:** {answer}\n")
                        break
                
                self.console.print("[italic yellow]El narrador está pensando...[/italic yellow]")
        
        # After 10 turns, the detective must solve
        self.console.print("\n[bold yellow]Has alcanzado el límite de 10 preguntas. Ahora debes resolver el misterio.[/bold yellow]")
        detective_model_prompt = self.detective_prompt + f"\nAquí está el resumen de la historia: '{story_summary}'\nHistorial de la conversación:\n{''.join(self.conversation_history)}\nDebes resolver el misterio. Empieza tu respuesta con 'RESUELVO:'."
        question = self.detective.generate_content(detective_model_prompt)
        self.console.print(f"\n[bold green]Detective:[/bold green] {question}")
        self.conversation_history.append(f"**Detective:** {question}\n")
        self._narrator_evaluates(question, solution, full_story_context)


    def _narrator_evaluates(self, final_answer, solution, full_story_context):
        """
        The Narrator evaluates the Detective's final answer.
        """
        evaluation_prompt = f"La respuesta final del detective es: '{final_answer}'. La solución real es: '{solution}'. ¿Resolvió el detective el misterio? Responde con '¡Has ganado!' o '¡Has perdido!' y luego revela la solución completa."
        result = self.narrator.generate_content(evaluation_prompt)
        
        self.console.print(f"\n[bold blue]Narrador:[/bold blue] {result}")
        self.conversation_history.append(f"**Narrador:** {result}\n")
        self.console.print("\n[bold yellow]¡Fin del juego![/bold yellow]")
