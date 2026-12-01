from functions.write_file import write_file

one = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
second = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
third = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")

print(one)
print(second)
print(third)