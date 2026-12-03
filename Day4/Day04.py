
# ============================================================
# DAY 4 - DREAM HOUSE PROPERTIES AI AGENT
# LangChain + Groq + Pydantic + Google Sheets
# ============================================================

# 1. INSTALL REQUIRED LIBRARIES
!pip install -q -U langchain langchain-groq gspread

import os
import gspread
import json

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError

from google.colab import auth, userdata
import google.auth

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage


# ============================================================
# 2. GROQ API CONNECTION
# ============================================================

GROQ_API_KEY = userdata.get("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("Please add GROQ_API_KEY in Google Colab Secrets.")

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

print("Groq connection successful!")


# ============================================================
# 3. GOOGLE SHEETS CONNECTION
# ============================================================

print("Connecting to Google Sheets...")

auth.authenticate_user()

credentials, project = google.auth.default()
gc = gspread.authorize(credentials)

SHEET_NAME = "Dream House Property Enquiries"

try:
    sh = gc.open(SHEET_NAME)
    print("Existing Google Sheet opened.")

except gspread.exceptions.SpreadsheetNotFound:
    sh = gc.create(SHEET_NAME)
    print("New Google Sheet created.")

ws = sh.sheet1

headers = [
    "Date",
    "Customer Name",
    "Property ID",
    "Preferred Location",
    "Budget (Lakhs)",
    "Bedrooms",
    "Enquiry Message"
]

if not ws.get_all_values():
    ws.append_row(headers)

print("Google Sheets connected successfully!")
print("Sheet URL:", sh.url)


# ============================================================
# 4. SAMPLE PROPERTY DATABASE
# ============================================================

properties = [
    {
        "property_id": 1,
        "type": "House",
        "location": "Rajahmundry",
        "price": 45.0,
        "bedrooms": 2,
        "area": 1200
    },
    {
        "property_id": 2,
        "type": "House",
        "location": "Rajahmundry",
        "price": 50.0,
        "bedrooms": 3,
        "area": 1500
    },
    {
        "property_id": 3,
        "type": "Villa",
        "location": "Kakinada",
        "price": 75.0,
        "bedrooms": 3,
        "area": 2000
    }
]

print("\nProperty database loaded successfully!")


# ============================================================
# 5. PYDANTIC MODEL FOR STRUCTURED ENQUIRY
# ============================================================

class PropertyEnquiry(BaseModel):

    customer_name: str = Field(
        description="Name of the customer",
        min_length=2
    )

    preferred_location: str = Field(
        description="Customer's preferred property location",
        min_length=2
    )

    property_id: Optional[int] = Field(
        default=None,
        description="Property ID if a specific property is selected",
        ge=1
    )

    budget_lakhs: Optional[float] = Field(
        default=None,
        description="Customer's budget in lakhs",
        gt=0
    )

    bedrooms: Optional[int] = Field(
        default=None,
        description="Required number of bedrooms",
        ge=1
    )

    enquiry_message: str = Field(
        description="Customer's property enquiry",
        min_length=3
    )


print("\nPydantic model created successfully!")


# ============================================================
# 6. STRUCTURED OUTPUT TEST
# ============================================================

structured_llm = llm.with_structured_output(PropertyEnquiry)

sample_message = """
My name is Ravi. I need a 3 bedroom house in Rajahmundry.
My budget is 50 lakhs. I want to know about suitable properties.
"""

try:
    structured_result = structured_llm.invoke(sample_message)

    print("\nSTRUCTURED OUTPUT:")
    print(structured_result.model_dump())

except Exception as e:
    print("Structured output test error:", e)


# ============================================================
# 7. TOOL 1 - GET PROPERTY DETAILS
# ============================================================

@tool
def get_property(property_id: int) -> str:
    """Get complete property details using a property ID."""

    for property in properties:

        if property["property_id"] == property_id:

            return f"""
            Property ID: {property['property_id']}
            Type: {property['type']}
            Location: {property['location']}
            Price: Rs. {property['price']} Lakhs
            Bedrooms: {property['bedrooms']}
            Area: {property['area']} sq.ft
            """

    return "Sorry, this property ID is not available in the demo catalogue."


# ============================================================
# 8. TOOL 2 - SEARCH PROPERTIES
# ============================================================

@tool
def search_properties(
    location: str = "",
    max_price_lakhs: float = 0,
    bedrooms: int = 0,
    property_type: str = ""
) -> str:
    """
    Search properties using location, maximum budget,
    number of bedrooms and property type.

    Use 0 for max_price_lakhs or bedrooms when no filter is required.
    """

    matching_properties = []

    for property in properties:

        if location and location.lower() not in property["location"].lower():
            continue

        if max_price_lakhs > 0 and property["price"] > max_price_lakhs:
            continue

        if bedrooms > 0 and property["bedrooms"] != bedrooms:
            continue

        if property_type and property_type.lower() != property["type"].lower():
            continue

        matching_properties.append(property)

    if not matching_properties:
        return "No matching properties found in the demo catalogue."

    result = "Matching Demo Properties:\n\n"

    for property in matching_properties:

        result += f"""
Property ID: {property['property_id']}
Type: {property['type']}
Location: {property['location']}
Price: Rs. {property['price']} Lakhs
Bedrooms: {property['bedrooms']}
Area: {property['area']} sq.ft
------------------------------
"""

    return result


# ============================================================
# 9. TOOL 3 - LOG CUSTOMER ENQUIRY
# ============================================================

@tool
def log_enquiry(
    customer_name: str,
    preferred_location: str,
    enquiry_message: str,
    property_id: int = 0,
    budget_lakhs: float = 0,
    bedrooms: int = 0,
    confirmed: bool = False
) -> str:
    """
    Save a customer property enquiry to Google Sheets.

    Save only after the customer explicitly confirms.
    Required: customer name, preferred location and enquiry message.
    """

    if not confirmed:
        return "Please get explicit confirmation from the customer before saving."

    try:

        enquiry = PropertyEnquiry(
            customer_name=customer_name,
            preferred_location=preferred_location,
            enquiry_message=enquiry_message,
            property_id=property_id if property_id > 0 else None,
            budget_lakhs=budget_lakhs if budget_lakhs > 0 else None,
            bedrooms=bedrooms if bedrooms > 0 else None
        )

        data = enquiry.model_dump()

        ws.append_row([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            data["customer_name"],
            data["property_id"] or "",
            data["preferred_location"],
            data["budget_lakhs"] or "",
            data["bedrooms"] or "",
            data["enquiry_message"]
        ])

        return "Customer enquiry successfully saved to Google Sheets!"

    except ValidationError as e:
        return f"Invalid enquiry details: {e}"

    except Exception as e:
        return f"Unable to save enquiry: {str(e)}"


print("\nAll three tools created successfully!")


# ============================================================
# 10. CREATE DREAM HOUSE AI AGENT
# ============================================================

SYSTEM = """
You are Dream House Properties AI Assistant.

Your job is to help customers find suitable properties.

RULES:

1. Be friendly and professional.
2. Understand customer property requirements.
3. Use search_properties to find matching properties.
4. Use get_property to show complete property details.
5. Never invent property prices, locations or areas.
6. Only provide information from the demo property database.
7. Clearly explain that the listings are sample demonstration records.
8. Do not claim that a property is currently available for sale.
9. Collect customer enquiry details when they want to submit an enquiry.
10. Ask for missing required details.
11. Before saving an enquiry, show the details to the customer
    and ask for explicit confirmation.
12. Call log_enquiry only after the customer explicitly confirms.
13. Do not save enquiries without confirmation.
14. If a customer speaks Telugu, respond in Telugu.
15. Keep answers simple and easy to understand.
"""

agent = create_agent(
    model=llm,
    tools=[
        get_property,
        search_properties,
        log_enquiry
    ],
    system_prompt=SYSTEM
)

print("\nDream House Properties AI Agent created successfully!")


# ============================================================
# 11. CHAT HISTORY
# ============================================================

history = []


# ============================================================
# 12. CHATBOT INTERFACE
# ============================================================

print("\n" + "=" * 55)
print("       DREAM HOUSE PROPERTIES AI ASSISTANT")
print("=" * 55)

print("Ask me about properties, prices and customer enquiries.")
print("Type 'exit' to stop the chatbot.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit", "stop"]:
        print("\nThank you for using Dream House Properties!")
        break

    if not user_input:
        continue

    try:

        response = agent.invoke({
            "messages": history + [
                HumanMessage(content=user_input)
            ]
        })

        history = response["messages"]

        final_message = history[-1].content

        if isinstance(final_message, list):
            final_message = json.dumps(final_message, ensure_ascii=False)

        print("\nAI Assistant:", final_message)

        print("\n--- AGENT TRACE ---")
        history[-1].pretty_print()

    except Exception as e:

        print("\nSorry! Something went wrong.")
        print("Error:", str(e))
        print("Please try again.")


# ============================================================
# END OF DAY 4 PROJECT
# ============================================================
