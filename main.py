import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse

# Load API key from env
load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY not found.")

# Create a client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# Create parser object, define accepted arguments
parser = argparse.ArgumentParser(
    prog="AI-agent",
    description="Fixes user's provided code directories"
)
parser.add_argument("user_prompt", type=str, help="User prompt")
# Create args to access 'args.user_prompt'
args = parser.parse_args()


# Get a response from the OpenRouter free model
response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": args.user_prompt,
        }
    ],
)

# Failed API request
if not response.usage:
    raise RuntimeError("Failed API request.")

# Print response
print(f"Prompt tokens: {response.usage.prompt_tokens}")
print(f"Response tokens: {response.usage.completion_tokens}")
print("Response:")
print(response.choices[0].message.content)

