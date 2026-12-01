from functions.run_python_file import run_python_file

calc_instructions = run_python_file("calculator", "main.py")
run_calc = run_python_file("calculator", "main.py", ["3 + 5"])
run_calc_test = run_python_file("calculator", "tests.py")
err1 = run_python_file("calculator", "../main.py")
err2 = run_python_file("calculator", "nonexistent.py")
err3 = run_python_file("calculator", "lorem.txt")

print(calc_instructions)
print(run_calc)
print(run_calc_test)
print(err1)
print(err2)
print(err3)