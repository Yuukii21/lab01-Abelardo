name = input("Enter your name: ")
age = input("Enter your age: ")
language = input("Enter your favorite programming language: ")

width = 48
top_bottom = f"+{'=' * width}+"
divider = f"+{'-' * width}+"

print(f"\n{top_bottom}")
print(f"|{'PROFILE CARD':^{width}}|")
print(f"{divider}")
print(f"| {'Name              : ' + name:<{width - 2}} |")
print(f"| {'Age               : ' + age:<{width - 2}} |")
print(f"| {'Favorite Language : ' + language:<{width - 2}} |")
print(f"{top_bottom}\n")