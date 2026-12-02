# Day 1: First LLM Chatbot (Dream Homes Properties Assistant)

## Goal

Build a first AI chatbot that calls an LLM through LangChain and Groq, and give it a system prompt so it answers customer questions related to real estate properties within a defined task.

## What this notebook does

1. Installs and imports `langchain_groq`.
2. Reads the Groq API key from Colab Secrets (`GROQ_API_KEY`) and creates the model: `ChatGroq(model="openai/gpt-oss-120b", temperature=0)`.
3. Defines a system prompt for the Dream Homes Properties Assistant:
   - **Facts:** Helps customers find houses, apartments, villas, and rental properties.
   - **Requirements:** Collects location, budget, property type, number of bedrooms, and buying or renting preferences.
   - **Rules:** Never invent property details, prices, availability, or locations. If information is unknown, clearly say so. Do not confirm bookings without actual confirmation.
   - **Format:** Gives polite, simple, and helpful replies in under 60 words.
4. Wraps the model call in an `ask(question)` function that sends a `system` message and a `human` message.
5. Tests the chatbot with the question: "I want to buy a 2BHK apartment in Hyderabad within 50 lakhs."
6. Introduces prompt injection awareness to identify suspicious instructions that try to override the chatbot's original rules.

## Key ideas

- **Message roles:** `system` (instructions), `human` (customer), `ai` (model's reply).
- **System prompt:** Keeps the chatbot focused on real estate assistance.
- **LLM integration:** Connects the chatbot to Groq through LangChain.
- **Prompt injection:** Understands attempts to manipulate the chatbot into ignoring its instructions.
- **Customer assistance:** Collects customer requirements and provides relevant guidance.

## How to run

1. Get a free API key at https://console.groq.com/keys
2. Open Google Colab.
3. Open **Secrets** (key icon), add `GROQ_API_KEY`, and enable **Notebook access**.
4. Install the required packages.
5. Run the notebook cells in order.
6. Test the chatbot with different property-related questions.

## Files

- `Day01.ipynb` – First LLM chatbot for Dream Homes Properties.
- `README.md` – Project overview and instructions.

## Expected Output

A working AI-powered real estate chatbot that understands customer requirements, answers property-related questions, and guides customers in finding suitable properties.

## Future Enhancements

- Add a Property Search Agent.
- Connect a real estate property database.
- Add a Site Visit Booking Agent.
- Add a Price Comparison Agent.
- Build a web interface using HTML, CSS, and JavaScript.
