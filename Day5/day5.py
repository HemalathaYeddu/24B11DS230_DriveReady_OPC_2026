
# ============================================================
# DAY 5 - DREAM HOUSE PROPERTIES
# MEMORY + RAG + CHROMADB + GROQ AI AGENT
# ============================================================

# 1. INSTALL LIBRARIES
!pip install -q -U langchain langchain-groq langgraph chromadb sentence-transformers

import os
import chromadb
from datetime import datetime

from google.colab import userdata
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction


# ============================================================
# 2. GROQ CONNECTION
# ============================================================

GROQ_API_KEY = userdata.get("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "Please add GROQ_API_KEY in Google Colab Secrets."
    )

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

print("Groq connection successful!")


# ============================================================
# 3. DREAM HOUSE PROPERTIES KNOWLEDGE BASE
# 18 FACTS - ONE FACT PER DOCUMENT
# ============================================================

property_facts = [
    "Dream House Properties is a demonstration real estate AI assistant project.",
    "The demo property catalogue contains three sample properties.",
    "Property ID 1 is a house located in Rajahmundry.",
    "Property ID 1 costs 45 lakh rupees.",
    "Property ID 1 has 2 bedrooms and an area of 1200 square feet.",
    "Property ID 2 is a house located in Rajahmundry.",
    "Property ID 2 costs 50 lakh rupees.",
    "Property ID 2 has 3 bedrooms and an area of 1500 square feet.",
    "Property ID 3 is a villa located in Kakinada.",
    "Property ID 3 costs 75 lakh rupees.",
    "Property ID 3 has 3 bedrooms and an area of 2000 square feet.",
    "The demo catalogue includes properties in Rajahmundry and Kakinada.",
    "Customers can search properties by location.",
    "Customers can search properties by maximum budget.",
    "Customers can search properties by number of bedrooms.",
    "Customers can search properties by property type, such as house or villa.",
    "Customers can submit a property enquiry with their name and preferred location.",
    "A customer enquiry should be saved only after the customer explicitly confirms."
]

fact_ids = [f"fact_{i:03d}" for i in range(1, len(property_facts) + 1)]

print("Number of property facts:", len(property_facts))


# ============================================================
# 4. CREATE CHROMADB COLLECTION
# ============================================================

# Sentence Transformers converts text into numerical embeddings.
embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# In-memory ChromaDB database.
chroma_client = chromadb.Client()

collection = chroma_client.get_or_create_collection(
    name="dream_house_knowledge",
    embedding_function=embedding_function,
    metadata={"hnsw:space": "cosine"}
)

# Avoid duplicate IDs when rerunning this cell.
existing_ids = set(collection.get()["ids"])
new_facts = [
    (fact_id, fact)
    for fact_id, fact in zip(fact_ids, property_facts)
    if fact_id not in existing_ids
]

if new_facts:
    collection.add(
        ids=[item[0] for item in new_facts],
        documents=[item[1] for item in new_facts]
    )

print("ChromaDB collection created successfully!")
print("Total stored facts:", collection.count())


# ============================================================
# 5. SEARCH FUNCTION
# ============================================================

def search_property_knowledge(question, number_of_results=3):
    """
    Search Dream House Properties knowledge using semantic similarity.

    Topics covered:
    property IDs, property prices, property types, locations,
    bedrooms, areas, property search filters, customer enquiries,
    and enquiry confirmation rules.

    Returns NO_MATCH if the knowledge base does not contain
    sufficiently relevant information.
    """

    results = collection.query(
        query_texts=[question],
        n_results=min(number_of_results, collection.count())
    )

    documents = results["documents"][0]
    distances = results["distances"][0]

    if not documents:
        return "NO_MATCH"

    # Cosine distance: lower means more similar.
    best_distance = distances[0]

    # Adjust this threshold after testing your questions.
    if best_distance > 0.65:
        return "NO_MATCH"

    output = "Relevant Dream House Properties facts:\n"

    for document, distance in zip(documents, distances):
        if distance <= 0.75:
            output += (
                f"\n- {document}"
                f"\n  Similarity distance: {distance:.3f}\n"
            )

    return output


# ============================================================
# 6. TEST CHROMADB SEARCH
# ============================================================

test_question = "What is the price of the two bedroom house?"

print("\nSEARCH QUESTION:")
print(test_question)

print("\nRETRIEVED KNOWLEDGE:")
print(search_property_knowledge(test_question))


# ============================================================
# 7. CREATE LANGCHAIN SEARCH TOOL
# ============================================================

@tool
def search_story(question: str) -> str:
    """
    Search the Dream House Properties knowledge base.

    Topics include sample property details, property IDs,
    prices, locations, bedrooms, areas, property types,
    search filters and customer enquiry rules.

    Returns NO_MATCH when the information is not available.
    """

    return search_property_knowledge(question)


print("\nRAG search tool created successfully!")


# ============================================================
# 8. CREATE AGENT WITH CONVERSATION MEMORY
# ============================================================

# InMemorySaver stores conversation checkpoints in memory.
checkpointer = InMemorySaver()

SYSTEM_PROMPT = """
You are Dream House Properties AI Assistant.

You help customers understand the sample property catalogue
and the enquiry process.

IMPORTANT RULES:

1. Use the search_story tool to answer questions about
   Dream House Properties knowledge.

2. Answer using only facts returned by the search tool.

3. If the tool returns NO_MATCH, say exactly:
   "That information is not available in the Dream House
   Properties knowledge base."

4. Never invent property prices, property locations,
   bedroom counts, areas, or business policies.

5. The catalogue contains sample demonstration properties.
   Do not claim that properties are verified live listings
   or currently available for sale.

6. Use conversation memory to understand follow-up questions.

7. Keep each customer's conversation separate using thread IDs.

8. Be friendly and give simple answers.

9. If the customer speaks Telugu, respond in Telugu.

10. If a customer asks about a fact not in the knowledge base,
    do not guess.
"""

agent = create_agent(
    model=llm,
    tools=[search_story],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=checkpointer
)

print("Dream House Properties RAG agent created!")


# ============================================================
# 9. TEST TWO DIFFERENT CUSTOMER THREADS
# ============================================================

print("\n========== CUSTOMER 1: RAVI ==========")

config_ravi = {
    "configurable": {
        "thread_id": "reader-ravi"
    }
}

response1 = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "My name is Ravi. I am interested in a house in Rajahmundry."
            }
        ]
    },
    config=config_ravi
)

print(response1["messages"][-1].content)


print("\n========== CUSTOMER 2: SRAVANI ==========")

config_sravani = {
    "configurable": {
        "thread_id": "reader-sravani"
    }
}

response2 = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "My name is Sravani. I want to know about villas."
            }
        ]
    },
    config=config_sravani
)

print(response2["messages"][-1].content)


# ============================================================
# 10. TEST MEMORY - CONTINUE RAVI'S CONVERSATION
# ============================================================

print("\n========== RAVI'S FOLLOW-UP ==========")

response3 = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What is my name and which location did I ask about?"
            }
        ]
    },
    config=config_ravi
)

print(response3["messages"][-1].content)


# ============================================================
# 11. TEST UNKNOWN QUESTIONS
# ============================================================

unknown_questions = [
    "What is the age of the owner?",
    "What is the name of the company founder?",
    "Which school is near Property ID 1?",
    "What is the exact street address of Property ID 2?"
]

print("\n========== UNKNOWN QUESTION TESTS ==========")

for question in unknown_questions:

    print("\nQuestion:", question)

    result = search_property_knowledge(question)

    print("Search result:", result)


# ============================================================
# 12. RETRIEVAL TESTS - 11 CHECKS
# ============================================================

retrieval_tests = [
    {
        "question": "What is the price of Property ID 1?",
        "expected": "45 lakh"
    },
    {
        "question": "How many bedrooms does Property ID 1 have?",
        "expected": "2 bedrooms"
    },
    {
        "question": "Where is Property ID 2 located?",
        "expected": "Rajahmundry"
    },
    {
        "question": "What is the price of Property ID 2?",
        "expected": "50 lakh"
    },
    {
        "question": "How large is Property ID 2?",
        "expected": "1500 square feet"
    },
    {
        "question": "What type of property is Property ID 3?",
        "expected": "villa"
    },
    {
        "question": "Where is Property ID 3 located?",
        "expected": "Kakinada"
    },
    {
        "question": "What is the price of Property ID 3?",
        "expected": "75 lakh"
    },
    {
        "question": "Can customers search by budget?",
        "expected": "maximum budget"
    },
    {
        "question": "Can customers search by bedrooms?",
        "expected": "number of bedrooms"
    },
    {
        "question": "When should an enquiry be saved?",
        "expected": "explicitly confirms"
    }
]

passed = 0
failed = 0

print("\n========== RETRIEVAL TEST RESULTS ==========")

for index, test in enumerate(retrieval_tests, start=1):

    result = search_property_knowledge(
        test["question"],
        number_of_results=5
    )

    # Check whether the expected information appears
    # in the retrieved documents.
    matched = (
        result != "NO_MATCH"
        and test["expected"].lower() in result.lower()
    )

    if matched:
        print(f"Test {index}: PASS")
        passed += 1

    else:
        print(f"Test {index}: FAIL")
        print("Question:", test["question"])
        print("Expected:", test["expected"])
        print("Retrieved:", result)
        failed += 1


total = len(retrieval_tests)
pass_rate = (passed / total) * 100

print("\n========== FINAL TEST SUMMARY ==========")
print("Total tests:", total)
print("Passed:", passed)
print("Failed:", failed)
print(f"Actual pass rate: {pass_rate:.2f}%")

if pass_rate >= 80:
    print("Target achieved: At least 80%")
else:
    print("Target not achieved. Review retrieval results and threshold.")


# ============================================================
# 13. INTERACTIVE CHATBOT
# ============================================================

print("\n" + "=" * 55)
print("   DREAM HOUSE PROPERTIES - DAY 5 RAG CHATBOT")
print("=" * 55)

print("Enter a customer thread ID to start or continue a chat.")
print("Use the same ID to continue that customer's conversation.")
print("Type 'exit' to stop.")

thread_id = input("\nCustomer thread ID: ").strip()

if not thread_id:
    thread_id = "customer-demo"

chat_config = {
    "configurable": {
        "thread_id": thread_id
    }
}

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit", "stop"]:
        print("\nThank you for using Dream House Properties!")
        break

    if not user_input:
        continue

    try:

        response = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            },
            config=chat_config
        )

        print("\nAI Assistant:")
        print(response["messages"][-1].content)

    except Exception as error:

        print("\nSomething went wrong:", error)
        print("Please try again.")


# ============================================================
# END OF DAY 5 - DREAM HOUSE PROPERTIES
# ============================================================
