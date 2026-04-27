import os
from google import genai
from google.genai import types

from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read specific file contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The full file path for the requested file"
            )
        },
        required=[
            "file_path"
        ]
    )
)

def get_file_content(working_directory, file_path):
    try:
        working_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir, file_path))
        target_val = os.path.commonpath([working_dir, target_path]) == working_dir

        if not target_val:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path, "r") as f:
            con = f.read(MAX_CHARS)
            if f.read(1):
                con += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return con

    except Exception as e:
        return f"Error: {e}"
