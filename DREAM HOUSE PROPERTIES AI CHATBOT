
# DREAM HOUSE PROPERTIES AI CHATBOT

import os
import json
from langchain_groq import ChatGroq
from google.colab import userdata

try:
    os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
except Exception:
    print("Please add GROQ_API_KEY in Colab Secrets")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# 1. SYSTEM PROMPT

SYSTEM = """
ROLE: You are an AI property assistant for Dream House Properties.

FACTS:
We help customers find houses and properties.
Properties are available in different locations.
Customers can search based on budget, location and bedrooms.

RULES:
Never invent property details.
Never promise a booking is confirmed.
If information is unavailable, say so.
Ask customers for missing information.

FORMAT:
Reply politely and simply.
Keep answers short and friendly.
"""

# 2. SAMPLE PROPERTY DATABASE

properties = [
    {
        "id": 1,
        "type": "House",
        "location": "Rajahmundry",
        "price": 45,
        "bedrooms": 2,
        "area": 1200
    },
    {
        "id": 2,
        "type": "House",
        "location": "Rajahmundry",
        "price": 50,
        "bedrooms": 3,
        "area": 1500
    },
    {
        "id": 3,
        "type": "Villa",
        "location": "Kakinada",
        "price": 75,
        "bedrooms": 3,
        "area": 2000
    }
]

# 3. PROPERTY SEARCH FUNCTION

def search_properties(location, budget, bedrooms):

    results = []

    for house in properties:
        if (house["location"].lower() == location.lower()
            and house["price"] <= budget
            and house["bedrooms"] >= bedrooms):

            results.append(house)

    return results


# 4. ASK FUNCTION

def ask(question):

    return llm.invoke([
        ("system", SYSTEM),
        ("human", question)
    ]).content


# 5. FEW-SHOT PROMPTING

FEW_SHOT_SYSTEM = """
Classify customer messages as exactly one word:
search, booking, question or complaint.
"""

examples = [
    ("human", "I want a house in Rajahmundry"),
    ("ai", "search"),

    ("human", "I want to book property number 1"),
    ("ai", "booking"),

    ("human", "What is the price of the house?"),
    ("ai", "question"),

    ("human", "The property information is incorrect"),
    ("ai", "complaint")
]

def classify(message):

    messages = (
        [("system", FEW_SHOT_SYSTEM)]
        + examples
        + [("human", message)]
    )

    return llm.invoke(messages).content.strip().lower()


# 6. JSON OUTPUT

JSON_SYSTEM = """
Extract customer property requirements.
Return ONLY valid JSON.

Keys:
location (string),
budget (number in lakhs),
bedrooms (number),
property_type (string).
"""

def extract_request(message):

    raw = llm.invoke([
        ("system", JSON_SYSTEM),
        ("human", message)
    ]).content

    raw = raw.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(raw)

    except json.JSONDecodeError:
        print("Invalid JSON:", raw)
        return {}


# 7. MEMORY BY HAND

MAX_TURNS = 6
history = []

def chat(question):

    history.append(("human", question))

    recent = history[-MAX_TURNS * 2:]

    reply = llm.invoke(
        [("system", SYSTEM)] + recent
    ).content

    history.append(("ai", reply))

    return reply


# 8. CHATBOT LOOP

print("Welcome to Dream House Properties!")
print("Ask me about houses, prices and locations.")
print("Type exit to stop.")

while True:

    user_input = input("You: ")

    if user_input.lower().strip() in ("bye", "exit", "quit"):
        print("Bot: Thank you for contacting Dream House Properties!")
        break

    try:
        print("Bot:", chat(user_input))

    except Exception as e:
        print("Bot: Something went wrong.", e)
