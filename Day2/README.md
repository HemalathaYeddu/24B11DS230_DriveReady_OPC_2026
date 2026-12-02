# Day 2: Real Estate Helpdesk Chatbot

## Goal

Learn how to control an LLM using a well-designed system prompt, and add few-shot examples, JSON output, and simple memory. The topic is a **Dream Homes Properties Real Estate Assistant**.

## What this notebook covers

| Section | What it shows |
|---|---|
| System prompt | Defines the AI assistant's Role, Facts, Rules and Format for real estate assistance. |
| `ask()` function | Sends customer questions to the LLM using a system prompt, without memory. |
| Few-shot prompting | Classifies customer messages as `property_search`, `site_visit` or `complaint` using example pairs. |
| JSON output | Extracts customer requirements such as location, budget, property type and bedrooms into JSON and parses them using `json.loads` (with a `JSONDecodeError` fallback). |
| Python basics | Uses dictionaries with `.get()`, type hints, docstrings and `try/except`. |
| Memory by hand | Stores the last `MAX_TURNS = 6` conversation turns and creates a chat loop that stops on `bye`, `exit` or `quit`. |

## Key ideas

- Without Facts, the chatbot may invent property information.
- Without Rules, the chatbot may make false promises about prices and availability.
- Without Format, answers may become too long.
- Few-shot prompting provides reference examples. It does not train the model.
- Valid JSON uses double quotes and lowercase `true` and `false`.
- Conversation history helps the chatbot remember customer requirements.
- Longer conversation history uses more tokens, so history is capped.

## Try these questions

- I want to buy a 3BHK apartment in Hyderabad.
- My budget is 50 lakhs. Suggest suitable properties.
- Can I schedule a site visit tomorrow?
- I am looking for a villa in Vijayawada.
- Hi, my name is Ravi. Later ask: What is my name? (memory test)

## How to run

1. Get a free API key at https://console.groq.com/keys
2. In Google Colab, open **Secrets** (key icon).
3. Add `GROQ_API_KEY` and enable **Notebook access**.
4. Run the notebook cells in order.
5. Test the chatbot with different real estate questions.
6. Type `bye` to stop the interactive chat.

## Files

- `Day02.ipynb` – Real Estate Helpdesk Chatbot.

## Expected Output

A real estate AI chatbot that understands customer requirements, classifies customer messages, extracts property details in JSON format, and remembers previous conversation details.
