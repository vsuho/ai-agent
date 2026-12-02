from call_function import available_functions
import json
import sys
from call_function import call_function
from setup import setup

def main():

    # Return values from setup.py
    client, messages, args = setup()

    # Agent loop to get the whole conversation (assistant messages and tool results)
    for _ in range(20):

        # Get a response from the OpenRouter free model
        # possible to call functions in available_functions
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions
        )
        # Store the API response in variable
        message = response.choices[0].message

        # Failed API request
        if not response.usage:
            raise RuntimeError("Failed API request.")

        # After each call, append model's message to the messages list
        messages.append(message)

        # Loop breaks when no tool_calls left
        if not message.tool_calls:
            print("Response:")
            print(message.content)
            break

        # Handle tool calls from the LLM
        for tool_call in message.tool_calls or []:

            result_message = call_function(tool_call, verbose=args.verbose)
            messages.append(result_message)
            if len(result_message["content"]) == 0:
                raise Exception("Content is empty.")
            if args.verbose:
                print(f"-> {result_message["content"]}")

        # If verbose flag is set, print user prompt and tokens
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

    # If the loop finished all 20 iterations without break   
    else:
        print("Error: Agent reached the iteration limit of 20 without a final response.")
        sys.exit(1)

if __name__ == "__main__":
    main()

    


