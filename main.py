import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function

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
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
# Create args to access 'args.user_prompt'
args = parser.parse_args()

# A list of messages that is passed to the response
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]


# Get a response from the OpenRouter free model
# possible to call functions in available_functions
response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions
)

# Failed API request
if not response.usage:
    raise RuntimeError("Failed API request.")

# If there are any tool_calls, print function name and arguments
message = response.choices[0].message

for tool_call in message.tool_calls:
    result_message = call_function(tool_call, verbose=args.verbose)
    if len(result_message["content"]) == 0:
        raise Exception("Content is empty.")
    if args.verbose:
        print(f"-> {result_message["content"]}")

# Print response
# If verbose flag is set, show user prompt and tokens
if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")

print("Response:")
print(response.choices[0].message.content)

