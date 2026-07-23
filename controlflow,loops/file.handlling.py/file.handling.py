import os  
os.makedirs("john_secrets", exist_ok=True)
open("john_secrets/notes.txt", "w").close()
try:
    with open("john_secrets/notes.txt", "w") as f:
        f.write("hello world")
        print("file created")
    with open("john_secrets/notes.txt", "r") as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("file not found")