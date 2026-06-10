from functions.get_files_info import get_files_info


print (f"Result for current directory:")
result1 = (get_files_info("calculator", "."))
print (result1)
print(f"Result for 'pkg' directory:")
result2 = (get_files_info("calculator","pkg"))
print(result2)
print(f"Result for '/bin' directory:")
result3 = (get_files_info("calculator","/bin"))
print(result3)
print(f"Result for '../' directory:")
result4 = (get_files_info("calculator","../"))
print(result4)