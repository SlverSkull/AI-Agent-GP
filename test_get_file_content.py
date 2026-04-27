from functions.get_file_content import get_file_content
from config import MAX_CHARS

lorem = get_file_content("calculator", "lorem.txt")
if len(lorem) > MAX_CHARS:
    print(f"{MAX_CHARS}\n{lorem[MAX_CHARS:]}")
else:
    print(len(lorem))

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))