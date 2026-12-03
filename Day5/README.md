# Day 5: Memory and RAG – Dream House Properties

## Purpose

This project applies the Day 5 Memory and RAG task to the Dream House Properties AI Agent.

The original RAG workflow extracts information, creates embeddings, retrieves relevant content, and uses a Groq model to answer questions. The customized version uses ChromaDB to store property facts and adds an agent with conversation memory.

## What Is Implemented

### 1. Knowledge in ChromaDB

Eighteen separate facts about Dream House Properties are stored as individual documents in a ChromaDB collection.

These facts cover:

- Property IDs and property types.
- Property prices and locations.
- Number of bedrooms and property areas.
- Property search options.
- Customer enquiry information.
- Customer confirmation before saving enquiries.

Each fact has its own ID, allowing the system to retrieve relevant information for different questions.

### 2. Search Tool

The `search_story(question)` tool searches the ChromaDB collection for facts related to the user's question.

Its docstring lists the topics covered by the knowledge base. The search tool uses Sentence Transformers embeddings to find relevant information based on meaning.

When a question is unrelated to the project or the information cannot be found with sufficient similarity, the tool returns `NO_MATCH` rather than treating unrelated information as a fact.

For example, when someone asks, "What is the price of Property ID 1?", the search tool retrieves the relevant facts about Property ID 1.

### 3. Agent and Checkpointer

The search tool is connected to an agent using Groq's `openai/gpt-oss-20b` model.

The agent uses `InMemorySaver` as a checkpointer to maintain conversation history. Each conversation is identified by a `thread_id`.

Two different thread IDs, `reader-ravi` and `reader-sravani`, are used to test whether separate conversations maintain their own histories.

Using the same thread ID continues an existing conversation, while using a different thread ID creates a separate conversation.

### 4. Handling Unknown Questions

The chatbot is instructed to answer using information retrieved from the Dream House Properties knowledge base.

If the search tool returns `NO_MATCH`, it should respond:

"That information is not available in the Dream House Properties knowledge base."

For example, the knowledge base does not specify:

- The property owner's age.
- The company founder's name.
- Nearby school names.
- Exact street addresses.

These questions help test whether the chatbot avoids making up answers.

If the chatbot guesses an unsupported answer, the system rules and retrieval threshold should be reviewed.

### 5. Testing and Pass Rate

The notebook includes eleven retrieval checks. Each test displays either PASS or FAIL, and the final cell calculates the overall pass rate.

The target given in the assignment is at least 80%.

The actual pass rate should be recorded after running the tests in Google Colab. It should not be assumed before execution.

## How to Run the Project

1. Open Google Colab.
2. Upload or open `Day5_Memory_RAG.ipynb`.
3. Install the required Python packages.
4. Add your `GROQ_API_KEY` to Colab Secrets.
5. Run the notebook cells from top to bottom.
6. Wait for the Sentence Transformers embedding model to download.
7. Create the ChromaDB collection and store the property facts.
8. Run the property retrieval tests.
9. Run the conversation memory tests using both thread IDs.
10. Run the unsupported-question tests.
11. Run all retrieval tests and record the actual pass rate.
12. Run the interactive chatbot cell to ask your own questions. Type `exit` to stop the conversation.

## Example Questions

- What is the price of Property ID 1?
- How many bedrooms does Property ID 1 have?
- Where is Property ID 2 located?
- What is the price of Property ID 2?
- What type of property is Property ID 3?
- Where is Property ID 3 located?
- Can customers search properties by budget?
- Can customers search by number of bedrooms?
- When should a customer enquiry be saved?
- What is the age of the property owner?
- What is the exact address of Property ID 1?

The last two questions test whether the chatbot correctly identifies information that is missing from the knowledge base.

## Technologies Used

- **Python:** Main programming language.
- **Google Colab:** Environment for running the notebook.
- **Groq:** Provides access to the language model.
- **ChromaDB:** Stores and retrieves property facts.
- **Sentence Transformers:** Converts text into embeddings for similarity search.
- **LangChain:** Connects the language model and search tool.
- **LangGraph:** Creates the agent and manages conversation checkpoints.

## Limitations

- The knowledge base contains sample Dream House Properties information rather than a complete real estate database.
- The properties are demonstration records and are not verified live property listings.
- ChromaDB uses in-memory storage in this notebook, so its data is cleared when the Colab runtime restarts.
- `InMemorySaver` stores conversation checkpoints in memory, so conversation history is not permanent after the runtime restarts.
- Retrieval thresholds may need adjustment depending on the questions and embedding results.
- A successful retrieval test does not guarantee that every generated answer will be correct. Unsupported-question responses should also be checked manually.

## Final Checklist

- [ ] Store 15–20 property facts in ChromaDB, one fact per document.
- [ ] Create `search_story()` with a docstring listing the covered topics.
- [ ] Add the search tool to the agent with a checkpointer.
- [ ] Test two different `thread_id` values.
- [ ] Confirm that the same thread ID remembers previous messages.
- [ ] Ask questions that the knowledge base does not cover.
- [ ] Confirm that the chatbot does not invent unsupported facts.
- [ ] Run all eleven retrieval tests.
- [ ] Record the actual pass rate.
- [ ] Aim for a pass rate of at least 80%.

**Workshop:** AI Agents Workshop – Day 5  
**Customized Business:** Dream House Properties
