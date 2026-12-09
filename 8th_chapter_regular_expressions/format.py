import re

name = input("What's your name? ").strip() 
matches = re.search(r"^(.+), (.+)$", name)
if matches:
    last, frist = matches.groups()
    name = f"{frist} {last}"
print(f"hello, {name}")


#if "," in name:
#    last, frist = name.split(", ")
#    name = f"{frist} {last}"
#print(f"hello, {name}") 