def get_files_info(working_directory, directory="."): 
    import os

    # Create and validate the full path
    target_directory = os.path.join(working_directory, directory)
    target_absolute = os.path.abspath(target_directory)
    working_absolute = os.path.abspath(working_directory)

    # Check if target directory is outside working directory
    if not target_absolute.startswith(working_absolute):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    # Check if path exists and is a directory
    if not os.path.exists(target_absolute):
        return f'Error: "{directory}" does not exist'
    if not os.path.isdir(target_absolute):
        return f'Error: "{directory}" is not a directory'

    try:
        # Get directory contents
        contents = []
        with os.scandir(target_absolute) as entries:
            for entry in entries:
                try:
                    size = os.path.getsize(entry.path)
                    contents.append(
                        f"- {entry.name}: file_size={size} bytes, is_dir={entry.is_dir()}"
                    )
                except OSError as e:
                    contents.append(f"Error: Cannot get info for {entry.name}: {str(e)}")

        if not contents:
            return "Directory is empty"
        
        return "\n".join(contents)

    except OSError as e:
        return f"Error: Failed to read directory contents: {str(e)}"