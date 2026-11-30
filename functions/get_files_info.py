import os 

# Get info of files in the working directory

def get_files_info(working_dir: str, dir: str = ".") -> str:
    try:
        # Limit agent's access to only working directory
        working_dir_abs = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, dir))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{dir}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f"Error: '{dir}' is not a directory"
        return f"Success: '{dir}' is within the working directory"

    except Exception as e:
        return f"Error: {e}"
