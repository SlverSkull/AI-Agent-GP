import os, subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run specific a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The full file path for the requested file"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="A list of arguments for the file"
            )
        },
        required=[
            "file_path"
        ]
    )
)

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir, file_path))
        target_val = os.path.commonpath([working_dir, target_path]) == working_dir

        if not target_val:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path[-3:] == ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_path]
        if args != None:
            command.extend(args)

        comp = subprocess.run(command, capture_output=True, cwd=working_dir, timeout=30, text=True)

        out = "---Output---"

        if comp.returncode != 0:
            out = f"{out}\nProcess exited with code {comp.returncode}"
        if (comp.stdout == None) and (comp.stderr == None):
            out = f"{out}\nNo output produced"
        else:
            out = f"{out}\nSTDOUT: {comp.stdout}\nSTDERR: {comp.stderr}"

        return out

    except Exception as e:
        return f"Error: executing Python file: {e}"
