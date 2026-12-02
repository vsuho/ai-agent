from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file
from collections.abc import Callable
import json

# Available functions for the LLM to call

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file
]

# Function to call one of available functions and return the result
# tool_call is message.tool_calls object
def call_function(tool_call, verbose: bool = False) -> dict:
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")

    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    # Mapping of function names to actual functions
    function_map: dict[str, Callable[..., str]] = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    # If function name is unknown, return error
    if function_name not in function_map:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }
    
    # Else, set working directory and return

    function_args["working_dir"] = "./calculator"

    selected_function = function_map[function_name]
    function_result = selected_function(**function_args)

    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": function_result
    }


    