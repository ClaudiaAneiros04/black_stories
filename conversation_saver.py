import datetime

def save_conversation(conversation_history, output_format="md"):
    """
    Saves the conversation history to a file.

    Args:
        conversation_history (list): A list of strings representing the conversation.
        output_format (str): The format of the output file (e.g., 'md', 'txt').
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"conversation_{timestamp}.{output_format}"

    with open(filename, "w", encoding="utf-8") as f:
        for line in conversation_history:
            f.write(line)

    print(f"\nConversation saved to {filename}")
