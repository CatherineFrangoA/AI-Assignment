
from groq import Groq
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

# Get question from user
question = input("Enter your question: ")

# Generate AI response
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "user", "content": question}
    ]
)

print("\nGroq Response:")
print(response.choices[0].message.content)
