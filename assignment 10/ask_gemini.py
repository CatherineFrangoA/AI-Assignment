
from dotenv import load_dotenv
from google import genai
import os

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Get question from user
question = input("Enter your question: ")

# Generate AI response
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=question
)

print("\nGemini Response:")
print(response.text)
