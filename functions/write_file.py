import os
from google.genai import types

def write_file(working_directory :str, file_path: str, content: str) -> str: 
    try:    
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_path = os.path.commonpath([working_dir_abs, target_path]) 
        #debug print(f"target_path: {target_path}")
        #debug print(f"isfile: {os.path.isfile(target_path)}")
        if  valid_target_path  != working_dir_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if  os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
    
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        with open(target_path, "w") as f: 
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="paths along the given file path and writes to the file, if the file doesn't exist, create it then append",
    parameters=types.Schema(
        type=types.Type.OBJECT,required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to the desired location",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content by which the function appends or overwrites to the given file designated by the file_path"
            
            ),
        
        
        },
    ),
)   