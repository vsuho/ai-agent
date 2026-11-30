from functions.get_files_info import get_files_info

# Basic test to call functions and print results

print(get_files_info("calculator", "."))
print(get_files_info("calculator", "/bin"))
print(get_files_info("calculator", "../"))
print(get_files_info("calculator", "main.py"))

