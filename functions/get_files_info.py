import os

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