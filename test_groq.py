import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Read API configuration
api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

# Initialize Groq client
client = Groq(api_key=api_key)

# Send a test request
response = client.chat.completions.create(
    model=model,
    messages=[
        {
            "role": "user",
            "content": "Reply with exactly: GROQ_CONNECTION_SUCCESS"
        }
    ]
)

# Display response
print("Groq API connected successfully!")
print("Model:", model)
print("Response:", response.choices[0].message.content)