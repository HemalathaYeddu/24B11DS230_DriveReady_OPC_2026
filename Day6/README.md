# Day 6 – Dream House Properties LangGraph Router

## Overview

This project is part of the **AI Agents Workshop – Day 6: Workflows, Planning and LangGraph**.

It demonstrates how to build an AI-powered property customer support system for **Dream House Properties** using LangGraph and LangChain.

The system receives customer messages, identifies their intent, and routes them to the appropriate specialized agent.

It supports property-related questions, property searches and customer enquiries.

## Project Name

`Day6_DreamHouse_LangGraph_Router`

## Objectives

- Understand workflows and multi-agent systems.
- Learn how to build a router using LangGraph.
- Classify customer messages using an LLM.
- Create specialized FAQ and Property Enquiry agents.
- Integrate tools with AI agents.
- Store and retrieve FAQ information using ChromaDB.
- Manage customer property enquiries using Python.
- Understand conditional routing using LangGraph.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | Building AI agents and tools |
| LangGraph | Workflow orchestration and routing |
| Groq | LLM inference |
| ChromaDB | Vector database for FAQ retrieval |
| Default ChromaDB embeddings | Convert FAQ text into embeddings |
| Pydantic | Structured output validation |
| Google Colab | Development environment |

## System Architecture

The project follows a router-based workflow architecture.

**Customer Message → Intent Classifier → Conditional Router**

Based on the identified intent, the message is sent to one of three paths:

1. **FAQ Agent:** Handles questions about property prices, locations, property types, bedrooms, site visits, home loans and property policies.
2. **Property Enquiry Agent:** Collects customer details, searches for suitable properties and saves demo enquiries after customer confirmation.
3. **Other Response:** Handles greetings and unrelated questions with a fixed response.

Each path ends after generating its response.

## Agents and Tools

### 1. FAQ Agent

Answers customer questions using the following tools:

- `search_faq()` – Retrieves relevant property information from ChromaDB.
- `get_property()` – Retrieves details using a property ID.
- `search_properties()` – Searches properties based on location, budget, bedrooms and property type.

### 2. Property Enquiry Agent

Handles customer property enquiries using:

- `get_property()` – Checks the selected property's details.
- `search_properties()` – Finds properties matching customer requirements.
- `log_enquiry()` – Saves customer enquiry details after confirmation.

The enquiry collects:

- Customer name
- Preferred location
- Property ID (optional)
- Budget in lakhs
- Number of bedrooms
- Enquiry message

The agent must ask for confirmation before saving an enquiry.

### 3. Intent Classifier

Uses structured output with Pydantic to classify customer messages into:

- `order` – Property enquiries, buying interest or site-visit requests.
- `faq` – Questions about properties, prices and policies.
- `other` – Greetings or unrelated questions.

### 4. LangGraph Router

Uses a `StateGraph` with conditional edges to direct customer messages to the appropriate node.

The workflow contains:

- `classify` – Identifies customer intent.
- `faq` – Handles property-related questions.
- `order` – Handles property enquiries.
- `other` – Provides a fixed response.

## Sample Property Catalogue

| Property ID | Type | Location | Price | Bedrooms | Area |
|---|---|---|---:|---:|---:|
| 1 | House | Rajahmundry | ₹45 Lakhs | 2 | 1200 sq.ft |
| 2 | House | Rajahmundry | ₹50 Lakhs | 3 | 1500 sq.ft |
| 3 | Villa | Kakinada | ₹75 Lakhs | 3 | 2000 sq.ft |

*Note: These are demonstration property records, not verified live listings.*

## Sample Test Cases

| Customer Message | Expected Route |
|---|---|
| What is the price of Property ID 1? | FAQ |
| Do you have villas in Kakinada? | FAQ |
| Find a 3-bedroom house in Rajahmundry. | FAQ |
| I want to enquire about Property ID 2. | Order |
| I want to arrange a property visit. | Order |
| Good morning! | Other |
| Who won the cricket match? | Other |

## Sample Output

**Property Information Query**

Customer: What is the price of Property ID 1?

Path: `classify → faq`

Reply: Property ID 1 is a 2-bedroom house in Rajahmundry. Its sample price is ₹45 Lakhs, and its area is 1200 sq.ft.

**Property Search Query**

Customer: Do you have villas in Kakinada?

Path: `classify → faq`

Reply: Yes. Our demo catalogue includes a villa in Kakinada with 3 bedrooms, 2000 sq.ft area and a sample price of ₹75 Lakhs.

**Property Enquiry**

Customer: I am Ravi. I want to enquire about Property ID 2.

Path: `classify → order`

Reply: The assistant collects the required enquiry details, reads them back and asks for confirmation before saving. After confirmation, it records a demo enquiry. No real purchase or site visit is confirmed.

**Unrelated Query**

Customer: Who won the cricket match?

Path: `classify → other`

Reply: Welcome to Dream House Properties! I can help you search properties and submit enquiries. What would you like to know?

## Project Structure

```text
Day6_DreamHouse_LangGraph_Router/
│
├── Day6_DreamHouse_LangGraph_Router.ipynb
├── README.md
├── requirements.txt
│
├── data/
│   └── property_faqs.txt
│
└── tests/
    └── test_cases.csv
```

## How to Run

1. Open the notebook in Google Colab.
2. Install the required dependencies.
3. Configure your Groq API key using Colab Secrets.
4. Run the notebook cells sequentially.
5. Initialize the sample property catalogue.
6. Create the FAQ knowledge base using ChromaDB.
7. Create the tools and specialized agents.
8. Build and compile the LangGraph workflow.
9. View the workflow diagram.
10. Test the router with different customer messages.
11. Test the property enquiry process and customer confirmation.
12. Run the interactive chatbot.

## Important Notes

- Dream House Properties is a demonstration project.
- Property prices and details are sample data.
- ChromaDB uses an in-memory collection in this notebook.
- Customer enquiries are stored in an in-memory Python list.
- Enquiries are lost when the Python runtime resets.
- No actual property purchase, payment or site visit is processed.
- Live property availability and real estate database integration are not included.
- The project is an educational prototype, not a production-ready real estate system.

## Learning Outcomes

Through this project, I learned:

- How workflows and multi-agent systems work.
- How to create specialized AI agents.
- How to use LangGraph StateGraph.
- How conditional routing works.
- How to classify customer messages using structured output.
- How to integrate tools with LLMs.
- How to use ChromaDB for semantic FAQ retrieval.
- How to pass information through LangGraph state.
- How to build and test an AI-powered property support workflow.

---

**Project:** Day 6 – Dream House Properties LangGraph Router  
**Workshop:** AI Agents Workshop – Level 3: Multi-Agent Systems  
**Built using:** Python, LangChain, LangGraph, ChromaDB and Groq
