from dotenv import load_dotenv
from openai import OpenAI
import argparse
import os
from prompts import system_prompt

def setup():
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

    return client, messages, args