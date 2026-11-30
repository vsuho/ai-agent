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
        
        # Get item names in target_dir
        items = os.listdir(target_dir)
    
        # Get name, size and is_dir for every item
        # and save them to the entries list
        entries = []
        for item in items:
            name = item
            item_path = os.path.join(target_dir, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            entries.append(f" - {name}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(entries)

    except Exception as e:
        return f"Error: {e}"

