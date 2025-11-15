# Black Stories AI

This project is a terminal-based application where two AI models from Gemini interact in a conversational game of "Black Stories".

## Project Description

- **Model 1 (Narrator):** Generates a "black story" (a mystery scenario) and provides an initial summary and question.
- **Model 2 (Detective):** Receives the summary and asks yes/no questions to solve the mystery.
- **User Interaction:** The user presses Enter to mediate the responses from the Narrator to the Detective.
- **Game End:** The game concludes when the Detective decides to provide a final answer.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/black-stories-ai.git
    cd black-stories-ai
    ```

2.  **Install dependencies using uv:**
    ```bash
    uv pip install -r pyproject.toml
    ```

## How to get Gemini API Keys

1.  Go to the [Google AI for Developers](https://aistudio.google.com/app/apikey) website.
2.  Click on "Get API key".
3.  Follow the instructions to create a new project and get your API key.
4.  Copy the API key.

## Configuration

1.  Create a `.env` file in the root of the project.
2.  Add your Gemini API key to the `.env` file:
    ```
    GEMINI_API_KEY="YOUR_API_KEY_HERE"
    ```

## Usage

Run the application from the root directory:

```bash
python main.py
```

### Command-line Arguments

-   `-p1` or `--provider1`: Specify the provider for the Narrator (`gemini` or `ollama`, default: `gemini`).
-   `-m1` or `--model1`: Specify the model for the Narrator (e.g., `gemini-pro`, `llama2`, default: `gemini-pro`).
-   `-p2` or `--provider2`: Specify the provider for the Detective (`gemini` or `ollama`, default: `gemini`).
-   `-m2` or `--model2`: Specify the model for the Detective (e.g., `gemini-pro`, `llama2`, default: `gemini-pro`).
-   `--ollama-host`: URL for the Ollama server (e.g., `http://localhost:11434`, default: local).
-   `-o` or `--output`: Specify the output format for the conversation log (default: `md`).

**Examples:**

Using Gemini models:
```bash
python main.py --provider1 gemini --model1 gemini-1.5-flash --provider2 gemini --model2 gemini-1.5-pro
```

Using Ollama models (local):
```bash
python main.py --provider1 ollama --model1 llama2 --provider2 ollama --model2 llama2
```

Using Ollama models (remote via IP):
```bash
python main.py --provider1 ollama --model1 llama2 --provider2 ollama --model2 llama2 --ollama-host http://192.168.1.100:11434
```
(Replace `192.168.1.100` with the actual IP address of your Ollama server.)

Mixing providers:
```bash
python main.py --provider1 gemini --model1 gemini-pro --provider2 ollama --model2 llama2 --ollama-host http://localhost:11434
```

## Project Structure

```
.
├── .env
├── .env.example
├── .gitignore
├── main.py
├── pyproject.toml
├── README.md
├── chat_orchestrator.py
├── conversation_saver.py
├── gemini_provider.py
├── ollama_provider.py
└── main.py
```

## Troubleshooting

-   **`ValueError: GEMINI_API_KEY not found`**: Ensure that you have created a `.env` file and added your API key to it.
-   **Model Errors**: If a model fails to generate a response, the application will print an error message. Check your internet connection and API key.
