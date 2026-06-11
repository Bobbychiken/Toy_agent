from functions.get_files_info import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(result)
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")