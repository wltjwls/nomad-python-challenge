# BLUEPRINT | DONT EDIT
playing = True

a = int(input("Choose a number:\n"))
b = int(input("Choose another one:\n"))
operation = input(
    "Choose an operation:\n    Options are: + , - , * or /.\n    Write 'exit' to finish.\n"
)
# /BLUEPRINT

# 👇🏻 YOUR CODE 👇🏻:

while playing:
    if operation == "+":
        print("Result:", a+b)
    elif operation == "-":
        print ("Result:", a-b)
    elif operation == "*":
        print ("Result:", a*b)
    elif operation == "/":
        print ("Result:", a/b)
    elif operation == "exit":
        playing = False
        break
    
    a = int(input("Choose a number:\n"))
    b = int(input("Choose another one:\n"))
    operation = input("Choose an operation:\n    Options are: + , - , * or /.\n    Write 'exit' to finish.\n")
# /YOUR CODE