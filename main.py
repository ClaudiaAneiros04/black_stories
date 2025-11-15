import argparse
from chat_orchestrator import ChatOrchestrator
from conversation_saver import save_conversation
import logging

# Basic logging configuration
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    """
    Main function to run the Black Stories AI game.
    """
    parser = argparse.ArgumentParser(description="Black Stories AI Game")
    parser.add_argument("-m1", "--model1", type=str, default="gemini-pro", help="Model for the Narrator")
    parser.add_argument("-m2", "--model2", type=str, default="gemini-pro", help="Model for the Detective")
    parser.add_argument("-p1", "--provider1", type=str, default="gemini", help="Provider for Model 1 ('gemini' or 'ollama')")
    parser.add_argument("-p2", "--provider2", type=str, default="gemini", help="Provider for Model 2 ('gemini' or 'ollama')")
    parser.add_argument("--ollama-host", type=str, default=None, help="URL for the Ollama server (e.g., 'http://localhost:11434')")
    parser.add_argument("-o", "--output", type=str, default="md", help="Output format for the conversation log (e.g., 'md', 'txt')")
    
    args = parser.parse_args()

    try:
        orchestrator = ChatOrchestrator(
            provider1=args.provider1, 
            model1_name=args.model1, 
            provider2=args.provider2, 
            model2_name=args.model2,
            ollama_host=args.ollama_host
        )
        orchestrator.start_game()
        save_conversation(orchestrator.conversation_history, output_format=args.output)
    except ValueError as e:
        logging.error(e)
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
