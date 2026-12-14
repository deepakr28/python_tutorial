import os
from dotenv import load_dotenv
from openai import OpenAI

# Load variables from .env
load_dotenv()

# Read API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key not found!")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Call OpenAI API
response = client.responses.create(
    model="gpt-4.1-mini",
    input="Hello! Introduce yourself."
)

print(response.output_text)