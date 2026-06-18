import os
from config import MAX_CHARACTER_LIMIT
from google.genai import types



def get_files_info(working_directory: str, directory: str = ".") -> str:
    try: 
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) 
        
        if  valid_target_dir  != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        file_list = []
        #return f'Success: "{directory}" is within the working directory'
        for items in os.listdir(target_dir): 
            full_item_path = os.path.join(target_dir, items)
            item_file_size = os.path.getsize(full_item_path) 
            item_is_dir = os.path.isdir(full_item_path) 
            
            item_string = f"- {items}: file_size={item_file_size} bytes, is_dir={item_is_dir}"
            file_list.append(item_string)
    
        return "\n".join(file_list)
    except Exception as e:
        return f"Error: {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_file_content(working_directory: str, file_path: str) -> str: 
    try:    
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_path = os.path.commonpath([working_dir_abs, target_path]) 
        #debug print(f"target_path: {target_path}")
        #debug print(f"isfile: {os.path.isfile(target_path)}")
        if  valid_target_path  != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_path, 'r') as f:
            read_contents = f.read(MAX_CHARACTER_LIMIT)
            if f.read(1):
                read_contents += f'[...File "{file_path}" truncated at {MAX_CHARACTER_LIMIT} characters]' 
        return read_contents
    except Exception as e: 
        return f"Error: {e}"
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="retrieves the contents of a particular file along given path",
    parameters=types.Schema(
        type=types.Type.OBJECT,required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to the desired file and read out the contents of said file",
            ),
        },
    ),
)