# Day 4 – Dream House Properties AI Agent

## Project Overview

Dream House Properties is an AI-powered real estate assistant developed as part of the AI Agents Workshop – Day 4.

The agent helps customers search for properties, check property prices, view property details, and submit property enquiries through a conversational interface. It uses tools to perform specific tasks and structured output to collect customer enquiry details accurately.

## Technologies Used

- Python
- LangChain
- LangChain-Groq
- Groq LLM
- Pydantic
- Google Colab
- Google Sheets
- gspread

## Features

### 1. Property Price Checking
- Checks the prices of properties available in the demo property catalogue.
- Provides property details based on the property ID.
- Gives a helpful response when a matching property is unavailable.

### 2. Property Search
- Searches properties based on customer requirements.
- Filters properties using:
  - Location
  - Budget
  - Number of bedrooms
  - Property type

### 3. Structured Enquiry Collection

Uses a Pydantic model named `PropertyEnquiry` to validate customer enquiry information:

- Customer name
- Property ID
- Preferred location
- Budget
- Number of bedrooms
- Enquiry message

### 4. Google Sheets Integration
- Saves confirmed customer enquiries to Google Sheets.
- Stores enquiry information in a structured format.
- Validates enquiry details before saving.

### 5. AI Agent with Tools

The Dream House Properties agent uses three tools:

- `get_property`
- `search_properties`
- `log_enquiry`

The agent collects missing enquiry details and asks for customer confirmation before saving an enquiry to Google Sheets.

## Property Catalogue

| Property ID | Property Type | Location | Price | Bedrooms | Area |
|---|---|---|---:|---:|---:|
| 1 | House | Rajahmundry | ₹45 Lakhs | 2 | 1200 sq.ft |
| 2 | House | Rajahmundry | ₹50 Lakhs | 3 | 1500 sq.ft |
| 3 | Villa | Kakinada | ₹75 Lakhs | 3 | 2000 sq.ft |

*Note: These are sample demonstration properties used for testing the AI agent. They are not verified live property listings.*

## Day 4 Tasks Completed

- Converted property-related business functions into LangChain tools using `@tool`.
- Created a Pydantic model for structured property enquiry information.
- Tested structured output using customer property enquiry messages.
- Integrated Google Sheets with the agent using a `log_enquiry` tool.
- Implemented property search based on location, budget, bedrooms, and property type.
- Added customer confirmation before saving enquiries.
- Inspected agent execution and tool traces using `pretty_print()`.

## Sample Test Scenarios

1. Searching for a house in Rajahmundry.
2. Checking the price of Property ID 1.
3. Finding properties within a budget of ₹50 Lakhs.
4. Searching for a three-bedroom house.
5. Checking properties in Kakinada.
6. Submitting an incomplete property enquiry.
7. Testing invalid enquiry details.
8. Confirming an enquiry before saving it to Google Sheets.

## Project Files

- `AI_Agent.ipynb` – Main Colab notebook containing the implementation.
- `business_facts.txt` – Dream House Properties business information, policies, and FAQs for the next RAG tutorial.
- `tests.csv` – Test scenarios and expected agent behaviour.
- `README.md` – Project documentation.

## How to Run

1. Open the notebook in Google Colab.
2. Install the required Python packages.
3. Add your `GROQ_API_KEY` to Colab Secrets.
4. Authenticate your Google account when prompted.
5. Run the notebook cells in order.
6. Interact with the Dream House Properties AI assistant.

## Security

- API keys and credentials must be stored securely.
- Do not upload API keys, passwords, or private credentials to GitHub.
- Keep Google Sheets sharing permissions restricted.
- Save customer enquiries only after obtaining customer confirmation.

## Learning Outcome

This project demonstrates how AI agents can use tools, validate structured data, handle customer property requests, and connect with external services such as Google Sheets to automate real-world real estate business workflows.

**Workshop:** AI Agents Workshop – Day 4  
**Customized Business:** Dream House Properties
