import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)"
            )
        }
    )
)

def get_files_info(working_directory, directory="."):
    try:
        working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir, directory))
        target_val = os.path.commonpath([working_dir, target_dir]) == working_dir

        if not target_val:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        items = []
        for i in os.listdir(target_dir):
            file = os.path.join(target_dir, i)
            items.append(f"- {i}: file_size={os.path.getsize(file)} bytes, is_dir={os.path.isdir(file)}")
        return "\n".join(items)
    except Exception as e:
        return f"Error: {e}"
