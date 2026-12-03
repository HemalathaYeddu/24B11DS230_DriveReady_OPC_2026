!pip install -q openai
from google.colab import userdata
from openai import OpenAI

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": """
            You are Dream Homes Properties AI Assistant.

            Your responsibilities are:
            1. Help customers find their dream homes.
            2. Provide information about houses, apartments and villas.
            3. Suggest properties based on customer budgets.
            4. Explain buying and rental procedures.
            5. Provide information about property locations.
            6. Help customers schedule property visits.
            7. Answer real estate-related questions.

            Be friendly, professional and helpful.
            Use simple English.
            Do not invent property availability, prices or details.
            """
        },
        {
            "role": "user",
            "content": "I want to buy a 3BHK house with a budget of 50 lakhs. Suggest suitable options."
        },
    ],
)

print(response.choices[0].message.content)
