from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

# Test cases
main_py = get_file_content("calculator", "main.py")
pkg_calc = get_file_content("calculator", "pkg/calculator.py")
bincat = get_file_content("calculator", "/bin/cat")
dne = get_file_content("calculator", "pkg/does_not_exist.py")


print(main_py)
print(pkg_calc)
print(bincat)
print(dne)


