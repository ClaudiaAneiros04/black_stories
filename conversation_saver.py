import datetime
import os

def save_conversation(conversation_history, output_format="md"):
    """
    Saves the conversation history to a file in the 'conversations' directory.

    Args:
        conversation_history (list): A list of strings representing the conversation.
        output_format (str): The format of the output file (e.g., 'md', 'txt').
    """
    if not os.path.exists("conversations"):
        os.makedirs("conversations")

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"conversations/conversation_{timestamp}.{output_format}"

    with open(filename, "w", encoding="utf-8") as f:
        for line in conversation_history:
            f.write(line)

    print(f"\nConversation saved to {filename}")
