"""
MODULE 13: FILE HANDLING
Run this file in a folder where you can create practice files.
"""

file_name = "practice_notes.txt"

# Writing (w creates or overwrites a file)
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Python file handling practice\n")
    file.writelines(["Reading files\n", "Writing files\n"])

# Reading
with open(file_name, "r", encoding="utf-8") as file:
    print("read():")
    print(file.read())

with open(file_name, "r", encoding="utf-8") as file:
    print("readline():", file.readline().strip())

with open(file_name, "r", encoding="utf-8") as file:
    print("readlines():", file.readlines())

# Append (a adds content at the end)
with open(file_name, "a", encoding="utf-8") as file:
    file.write("Appended line\n")

# Iterate over file lines
with open(file_name, "r", encoding="utf-8") as file:
    for line in file:
        print("Line:", line.strip())

print("Created/updated:", file_name)
