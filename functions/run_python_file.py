import subprocess 
import os

def run_python_file(working_dir: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        # Limit agent's access to only working directory
        working_dir_abs = os.path.abspath(working_dir)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        endswith_py = file_path.endswith(".py")
        if not endswith_py:
            return f'Error: "{file_path}" is not a Python file'

        # Create a command to run subprocess
        command = ["python", target_file]
        if args is not None:
            command.extend(args)

        # Store the subprocess.run CompletedProcess object as a variable
        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        # Creating the output
        output_parts = []
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
        
        if len(result.stdout) == 0 and len(result.stderr) == 0:
            output_parts.append("No output produced")
        
        else:
            if len(result.stdout) > 0:
                output_parts.append(f"STDOUT: {result.stdout}")
            if len(result.stderr) > 0:
                output_parts.append(f"STDERR: {result.stderr}")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"