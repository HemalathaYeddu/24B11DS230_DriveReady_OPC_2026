# Day 3: Dream House Properties AI Assistant with LangChain

## Goal
Rebuild the Dream House Properties chatbot using LangChain building blocks. Connect Google Gemini, create a reusable prompt template, add conversation memory, test the assistant with real customer questions, and get a first look at an AI agent.

## What this notebook covers

| Section | What it shows |
|---|---|
| Setup | `ChatGoogleGenerativeAI` using a Gemini API key from Colab Secrets |
| Prompt template | `ChatPromptTemplate` with role, property information and rules |
| Memory | `MessagesPlaceholder("history")` and `RunnableWithMessageHistory` |
| Chain | `prompt | llm | StrOutputParser()` |
| Retry | Retries Gemini requests when the service is busy or rate-limited |
| Tests | 10 customer questions stored in `tests.csv` |
| Improve | Change one prompt instruction and compare test results |
| Temperature | Run the same question twice with temperature 1.0 |
| Agent sneak peek | `create_agent()` with an empty tools list |
| Python practice | `late_fine()` and `is_available()` functions |

## Project structure

```text
Dream-House-Properties/
│
├── README.md
├── Day03.ipynb
└── tests.csv
```

## Requirements

- Python
- Google Colab
- Gemini API key
- LangChain
- Google Generative AI integration

## How to run

1. Open Google AI Studio: https://aistudio.google.com/apikey
2. Create a Gemini API key.
3. Open your notebook in Google Colab.
4. Click the **Secrets** key icon.
5. Add a secret named `GEMINI_API_KEY`.
6. Paste your Gemini API key and enable Notebook access.
7. Run the installation and setup cells.
8. Run the remaining cells in order.
9. Keep `tests.csv` in the same folder as the notebook, or run the cell that creates it.
10. Run the tests and compare the results.

## Key concepts

- **Prompt template:** A reusable message format with blanks.
- **Memory:** Stores earlier messages so the chatbot can remember the conversation.
- **Chain:** Connects the prompt, language model and output parser.
- **Retry:** Tries a request again when Gemini is temporarily unavailable.
- **Agent:** An AI system that can decide what action to take using tools.
- **Temperature:** Controls how varied or creative the model's responses may be.

## Important note

This Day 3 version answers using the property information included in its prompt. It does not yet search the SQLite database or book properties. Database searching and other actions can be added as tools in the next stage.

## Results

Fill this table after running the notebook.

| Run | What changed | Tests passed |
|---|---|---|
| Baseline | Original prompt | __ / 10 |
| After my one change | Improved prompt | __ / 10 |
| Temperature 1.0, run 1 | First response | Not scored |
| Temperature 1.0, run 2 | Second response | Not scored |

## Learning outcome

By completing Day 3, you will understand how to build a conversational assistant with LangChain, use Gemini as the model provider, maintain conversation history, test responses and understand the basic idea of an AI agent.
