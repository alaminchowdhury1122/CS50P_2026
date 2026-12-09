name = input("What's your name? ").strip()

if "," in name:
    last, frist = name.split(", ")
    name = f"{frist} {last}"
print(f"hello, {name}")