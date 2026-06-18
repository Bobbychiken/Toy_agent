import os
import subprocess
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try: 
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) 
        
        if  valid_target_dir  != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
           return f'Error: "{file_path}" is not a Python file' 
        
        command = ["python", target_dir]

        if args: 
            command.extend(args)


        result = subprocess.run(command,
            cwd = working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )
        
        output = []

        # case 1: non-zero exit code
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        # case 2: no output at all
        if not result.stdout and not result.stderr:
            output.append("No output produced")

        # case 3: there IS stdout
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")

        # case 4: there IS stderr
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")

        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file:  {e}"



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="sources a .py file to run",
    parameters=types.Schema(
        type=types.Type.OBJECT,required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to the desired file and run the .py file as intended",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING), 
                description="a list of arguments with values"
            ),
        
        
        },
    ),
)