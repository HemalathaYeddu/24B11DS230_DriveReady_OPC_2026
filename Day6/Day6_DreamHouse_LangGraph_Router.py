
# ============================================================
# DAY 6 - DREAM HOUSE PROPERTIES
# LANGGRAPH WORKFLOW + FAQ AGENT + ENQUIRY AGENT
# ============================================================

!pip install -q -U langchain langchain-groq langgraph chromadb

import os
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from google.colab import userdata
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.graph import StateGraph, START, END
import chromadb

# ------------------------------------------------------------
# 1. GROQ API KEY
# ------------------------------------------------------------

try:
    os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
except Exception:
    raise ValueError(
        "Please add GROQ_API_KEY to Google Colab Secrets."
    )

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# ------------------------------------------------------------
# 2. SAMPLE PROPERTY DATABASE
# ------------------------------------------------------------

PROPERTIES = {
    1: {
        "property_id": 1,
        "type": "House",
        "location": "Rajahmundry",
        "price_lakhs": 45,
        "bedrooms": 2,
        "area_sqft": 1200
    },
    2: {
        "property_id": 2,
        "type": "House",
        "location": "Rajahmundry",
        "price_lakhs": 50,
        "bedrooms": 3,
        "area_sqft": 1500
    },
    3: {
        "property_id": 3,
        "type": "Villa",
        "location": "Kakinada",
        "price_lakhs": 75,
        "bedrooms": 3,
        "area_sqft": 2000
    }
}

# ------------------------------------------------------------
# 3. DEMO PROPERTY FAQ KNOWLEDGE BASE
# ------------------------------------------------------------

FAQS = {
    "property_search":
        "Customers can search properties by location, budget, "
        "property type and number of bedrooms.",

    "property_details":
        "The demo property catalogue contains houses and villas. "
        "Property details include location, price, bedrooms and area.",

    "site_visit":
        "Customers can submit an enquiry to request information "
        "about arranging a property site visit. A representative "
        "must confirm the visit.",

    "price":
        "The displayed prices are sample prices in lakhs. "
        "They are demonstration data, not verified market prices.",

    "home_loan":
        "Customers should contact their bank or financial institution "
        "for home loan eligibility, interest rates and loan approval.",

    "documents":
        "Property documents must be checked and verified by the "
        "appropriate legal professional before a purchase.",

    "enquiry":
        "Customers can submit an enquiry with their name, property "
        "preference, budget and contact requirements.",

    "availability":
        "The project contains sample property records only. "
        "Live availability has not been connected."
}

# ------------------------------------------------------------
# 4. CREATE CHROMADB FAQ COLLECTION
# ------------------------------------------------------------

chroma_client = chromadb.Client()

faq_collection = chroma_client.get_or_create_collection(
    name="dream_house_faq"
)

faq_collection.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)

print("FAQ records stored:", faq_collection.count())

# ------------------------------------------------------------
# 5. ENQUIRY STORAGE
# ------------------------------------------------------------

enquiries = []

class PropertyEnquiry(BaseModel):
    customer_name: str
    preferred_location: str
    property_id: int = 0
    budget_lakhs: float = 0
    bedrooms: int = 0
    enquiry_message: str

# ------------------------------------------------------------
# 6. PROPERTY TOOLS
# ------------------------------------------------------------

@tool
def get_property(property_id: int) -> str:
    """Get details of a property using its property ID."""

    property_data = PROPERTIES.get(property_id)

    if not property_data:
        return "Property ID not found in the demo catalogue."

    return str(property_data)


@tool
def search_properties(
    location: str = "",
    max_price_lakhs: float = 0,
    bedrooms: int = 0,
    property_type: str = ""
) -> str:
    """Search demo properties by location, maximum budget,
    bedroom count and property type."""

    results = []

    for p in PROPERTIES.values():

        if location and location.lower() not in p["location"].lower():
            continue

        if max_price_lakhs > 0 and p["price_lakhs"] > max_price_lakhs:
            continue

        if bedrooms > 0 and p["bedrooms"] != bedrooms:
            continue

        if property_type and property_type.lower() != p["type"].lower():
            continue

        results.append(p)

    if not results:
        return "No matching properties found in the demo catalogue."

    return str(results)


@tool
def search_faq(question: str) -> str:
    """Search Dream House Properties FAQs about property search,
    property details, site visits, prices, home loans, documents,
    enquiries and property availability."""

    result = faq_collection.query(
        query_texts=[question],
        n_results=3
    )

    documents = result["documents"][0]

    if not documents:
        return "NO_MATCH"

    return "\n".join(documents)


@tool
def log_enquiry(
    customer_name: str,
    preferred_location: str,
    property_id: int = 0,
    budget_lakhs: float = 0,
    bedrooms: int = 0,
    enquiry_message: str = "",
    confirmed: bool = False
) -> str:
    """Save a customer property enquiry after the customer
    explicitly confirms the details."""

    if not confirmed:
        return "Please get customer confirmation before saving."

    if not customer_name.strip():
        return "Customer name is required."

    enquiry = PropertyEnquiry(
        customer_name=customer_name,
        preferred_location=preferred_location,
        property_id=property_id,
        budget_lakhs=budget_lakhs,
        bedrooms=bedrooms,
        enquiry_message=enquiry_message
    )

    enquiries.append(enquiry.model_dump())

    return (
        "Demo enquiry saved successfully. "
        "No real booking or site visit has been confirmed."
    )

# ------------------------------------------------------------
# 7. INTENT CLASSIFIER USING PYDANTIC
# ------------------------------------------------------------

class Intent(BaseModel):
    intent: Literal["order", "faq", "other"] = Field(
        description=(
            "order = wants to enquire about, buy or arrange a "
            "property visit; faq = asks about property information "
            "or policies; other = greetings or unrelated questions"
        )
    )

classifier = llm.with_structured_output(Intent)

# ------------------------------------------------------------
# 8. FAQ AGENT
# ------------------------------------------------------------

FAQ_PROMPT = """
You are the FAQ assistant for Dream House Properties.

Use search_faq for questions about property information and policies.
Use get_property for a specific property ID.
Use search_properties to find matching demo properties.

Rules:
- Use tools for property facts.
- Never invent prices, addresses or availability.
- Clearly say when information is not available.
- The catalogue contains demonstration records, not live listings.
- Do not claim that a site visit is confirmed.
- Keep answers simple and friendly.
"""

faq_agent = create_agent(
    model=llm,
    tools=[
        search_faq,
        get_property,
        search_properties
    ],
    system_prompt=FAQ_PROMPT
)

# ------------------------------------------------------------
# 9. PROPERTY ENQUIRY AGENT
# ------------------------------------------------------------

ORDER_PROMPT = """
You are the Property Enquiry Assistant for Dream House Properties.

Help customers submit property enquiries.

Collect:
1. Customer name
2. Preferred location
3. Property ID, if known
4. Budget in lakhs
5. Number of bedrooms
6. Enquiry message

Rules:
- Use search_properties to find matching demo properties.
- Use get_property when a customer gives a property ID.
- Ask for missing enquiry details.
- Read back the enquiry details before saving.
- Never call log_enquiry until the customer explicitly confirms.
- Pass confirmed=True only after that confirmation.
- Saving an enquiry does not confirm a purchase or site visit.
- Never invent property availability.
- Keep replies friendly and under 80 words.
"""

order_agent = create_agent(
    model=llm,
    tools=[
        get_property,
        search_properties,
        log_enquiry
    ],
    system_prompt=ORDER_PROMPT
)

# ------------------------------------------------------------
# 10. LANGGRAPH STATE
# ------------------------------------------------------------

class PropertyState(TypedDict):
    message: str
    intent: str
    reply: str

# ------------------------------------------------------------
# 11. LANGGRAPH NODES
# ------------------------------------------------------------

def classify(state: PropertyState) -> dict:
    result = classifier.invoke(state["message"])
    return {"intent": result.intent}


def ask_agent(agent, message: str) -> str:
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": message}
        ]
    })

    return result["messages"][-1].content


def answer_faq(state: PropertyState) -> dict:
    reply = ask_agent(
        faq_agent,
        state["message"]
    )
    return {"reply": reply}


def take_order(state: PropertyState) -> dict:
    reply = ask_agent(
        order_agent,
        state["message"]
    )
    return {"reply": reply}


def other(state: PropertyState) -> dict:
    return {
        "reply": (
            "Welcome to Dream House Properties! "
            "I can help you search properties and submit enquiries. "
            "What would you like to know?"
        )
    }

# ------------------------------------------------------------
# 12. CONDITIONAL ROUTER
# ------------------------------------------------------------

def route(state: PropertyState) -> str:
    return state["intent"]


builder = StateGraph(PropertyState)

builder.add_node("classify", classify)
builder.add_node("faq", answer_faq)
builder.add_node("order", take_order)
builder.add_node("other", other)

builder.add_edge(START, "classify")

builder.add_conditional_edges(
    "classify",
    route,
    {
        "order": "order",
        "faq": "faq",
        "other": "other"
    }
)

builder.add_edge("faq", END)
builder.add_edge("order", END)
builder.add_edge("other", END)

graph = builder.compile()

print("Dream House Properties LangGraph Router created!")

# ------------------------------------------------------------
# 13. VIEW THE LANGGRAPH WORKFLOW
# ------------------------------------------------------------

from IPython.display import Image, display

display(
    Image(graph.get_graph().draw_mermaid_png())
)

# ------------------------------------------------------------
# 14. TEST THE ROUTER
# ------------------------------------------------------------

tests = [
    "What is the price of Property ID 1?",
    "Do you have villas in Kakinada?",
    "I am Ravi. I want to enquire about Property ID 2.",
    "Good morning!",
    "Who won the cricket match?"
]

for msg in tests:

    print("\nCustomer:", msg)
    print("Workflow:")

    for step in graph.stream(
        {"message": msg},
        stream_mode="updates"
    ):
        print(step)

# ------------------------------------------------------------
# 15. VIEW SAVED DEMO ENQUIRIES
# ------------------------------------------------------------

print("\nSaved Demo Enquiries:")

for enquiry in enquiries:
    print(enquiry)

print("\nTotal saved enquiries:", len(enquiries))

# ------------------------------------------------------------
# 16. INTERACTIVE CHAT
# ------------------------------------------------------------

print("\nDream House Properties AI Assistant")
print("Type 'exit' to stop.")

while True:

    message = input("\nYou: ").strip()

    if message.lower() == "exit":
        print("Thank you for contacting Dream House Properties!")
        break

    result = graph.invoke({
        "message": message
    })

    print("\nAssistant:", result["reply"])
    print("Selected route:", result["intent"])
