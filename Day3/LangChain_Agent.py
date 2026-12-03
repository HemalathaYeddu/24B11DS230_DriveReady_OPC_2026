
!pip install -q langchain langchain-groq

import os
import pandas as pd
from google.colab import userdata
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# 1. Connect Groq API
api_key = userdata.get("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please add GROQ_API_KEY in Google Colab Secrets.")

os.environ["GROQ_API_KEY"] = api_key

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

print("Groq connected successfully!")

# 2. Dream House Properties Data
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

# 3. System Prompt
SYSTEM = """
ROLE:
You are a friendly AI Property Assistant for Dream House Properties.

PROPERTY DETAILS:
{property_data}

RULES:
1. Answer using only the provided property details.
2. Never invent property prices or locations.
3. Price is given in Lakhs.
4. Help customers find properties based on their requirements.
5. If information is unavailable, say:
   Sorry, this property is not listed in our demo data.
6. Do not claim that a property is booked or available for sale.
7. Remember the customer's name during the conversation.
8. Reply in English or Telugu according to the customer.

FORMAT:
Give simple, friendly answers.
Use bullet points when showing properties.
"""

property_data = "\n".join(
    [
        f"Property ID: {p['id']}, Type: {p['type']}, "
        f"Location: {p['location']}, Price: Rs {p['price']} Lakhs, "
        f"Bedrooms: {p['bedrooms']}, Area: {p['area']} sq.ft"
        for p in properties
    ]
)

# 4. Create LangChain Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()

# 5. Chat History
history = []

def ask(question):

    answer = chain.invoke({
        "property_data": property_data,
        "history": history,
        "question": question
    })

    history.extend([
        ("human", question),
        ("ai", answer)
    ])

    return answer

# 6. Property Search Function
def search_properties(location=None, max_price=None, bedrooms=None):

    results = properties

    if location:
        results = [
            p for p in results
            if p["location"].lower() == location.lower()
        ]

    if max_price is not None:
        results = [
            p for p in results
            if p["price"] <= max_price
        ]

    if bedrooms is not None:
        results = [
            p for p in results
            if p["bedrooms"] == bedrooms
        ]

    return results

# 7. Price Calculation
def calculate_total_price(price, quantity):
    return price * quantity

# 8. CSV Testing
test_data = [
    ["What is the price of Property 1?", "45"],
    ["Where is Property 1 located?", "Rajahmundry"],
    ["How many bedrooms does Property 1 have?", "2"],
    ["What is the area of Property 1?", "1200"],
    ["What is the price of Property 2?", "50"],
    ["Where is Property 3 located?", "Kakinada"],
    ["What is the price of Property 3?", "75"],
    ["How many bedrooms does Property 3 have?", "3"],
    ["Show houses in Rajahmundry", "Rajahmundry"],
    ["Do you have villas?", "Villa"]
]

pd.DataFrame(
    test_data,
    columns=["question", "must_include"]
).to_csv("tests.csv", index=False)

def run_tests(max_tests=None):

    df = pd.read_csv("tests.csv")

    if max_tests:
        df = df.head(max_tests)

    passed = 0

    for _, row in df.iterrows():

        answer = ask(row["question"])

        expected = str(row["must_include"]).lower()

        if expected in answer.lower():
            print("PASS:", row["question"])
            passed += 1
        else:
            print("FAIL:", row["question"])
            print("Answer:", answer)

    total = len(df)

    print("\nTEST RESULTS")
    print("Passed:", passed)
    print("Total:", total)
    print("Accuracy:", round(passed / total * 100, 2), "%")

# 9. Chatbot Interface
print("\n===================================")
print(" DREAM HOUSE PROPERTIES AI CHATBOT")
print("===================================")
print("Ask about houses, prices and locations.")
print("Type 'exit' to stop.")
print("Type 'search' to search properties.")
print("Type 'test' to run CSV tests.\n")

while True:

    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Bot: Thank you for contacting Dream House Properties!")
        break

    elif user_input.lower() == "test":
        run_tests(max_tests=3)

    elif user_input.lower() == "search":

        location = input("Enter location (or press Enter): ").strip()
        price = input("Maximum price in Lakhs (or press Enter): ").strip()
        beds = input("Number of bedrooms (or press Enter): ").strip()

        results = search_properties(
            location=location or None,
            max_price=float(price) if price else None,
            bedrooms=int(beds) if beds else None
        )

        if results:
            print("\nMatching Properties:")
            for p in results:
                print(
                    f"\nProperty ID: {p['id']}\n"
                    f"Type: {p['type']}\n"
                    f"Location: {p['location']}\n"
                    f"Price: Rs {p['price']} Lakhs\n"
                    f"Bedrooms: {p['bedrooms']}\n"
                    f"Area: {p['area']} sq.ft"
                )
        else:
            print("No matching properties found.")

    else:
        try:
            print("\nBot:", ask(user_input), "\n")
        except Exception as e:
            print("Error:", e)
