name = input("What is the Answer to the Great Question of Life, the Universe and Everything?: ")
name = name.lower().strip()
if name == "42" or name == "forty-two" or name == "forty two":
    print("Yes")
else:
    print("No")
