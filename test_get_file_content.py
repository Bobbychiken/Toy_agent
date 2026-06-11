from functions.get_files_info import get_file_content

result = get_file_content("calculator", "lorem.txt")
#print(result)
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

result1 = get_file_content("calculator","main.py")
print(result1)
#print(f"main.py lenght: {len(result1)}")
#print(f"main.py truncated: {'truncated' in result1}")

result2 = get_file_content("calculator","pkg/calculator.py")
print(result2)
#print(f"pkg/calculator.py lenght: {len(result2)}")
#print(f"pkg/calculator.py truncated: {'truncated' in result2}")

result3 = get_file_content("calculator","/bin/cat")
print(result3)
#print(f"/bin/cat lenght: {len(result3)}")
#print(f"/bin/cat truncated: {'truncated' in result3}")

result4 = get_file_content("calculator","pkg/does_not_exist.py")
print(result4)
#print(f"pkg/does_not_exist.py lenght: {len(result4)}")
#print(f"pkg/does_not_exist.py truncated: {'truncated' in result4}")