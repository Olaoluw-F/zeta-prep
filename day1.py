name = input("type your name: ")
age = input("type your age: ")
gpa = input("type your gpa: ")
intern = input ("are you an intern, yes or no: ")
if intern.upper() == "NO":
    intern = True
    print(f" hello {name}, I'm also {age}, but your gpa of {gpa} is better than mine, are you an intern? 'The rumors that I'm an intern are {intern}'")
else:
    intern = False
    print(f" hello {name}, I'm also {age}, but your gpa of {gpa} is better than mine, are you an intern? 'The rumors that I'm an intern are {intern}'")






