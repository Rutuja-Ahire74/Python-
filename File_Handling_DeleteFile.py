import os

os.remove("abc.txt")

if os.path.exists("gradesop.txt"):
    os.remove("gradesop.txt")