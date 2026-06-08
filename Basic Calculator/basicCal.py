
print("Welcome to the calculator")

# a = float(input("enter the value of 1st input : "))
# b = float(input("enter the value of 2ndt input : "))
# def number1(n1):
#     return n1

# def number2(n2):
#     return n2
    

# def show_optoin():
#     return """
#         1. summation
#         2. substraction
#         3. multiplicatoin
#         4. divison
# """
# print(show_optoin())

# i = int(input("Enter what do you want to do : "))
# match i:
#     case 1:
#         print("The summation is : ",a+b)
#     case 2:
#         print("The subtraction is : ",a-b)
#     case 3:
#         print("The multiplication is : ",a*b)
#     case 4:
#         print("The division is : ",a/b)

# reply = input("you got the right answer..?? say yes or no just -> ")

# match reply:
#     case "yes":
#         print("thank you so much for the reply")
#     case "no":
#         print("I'm sorry, lets try again")
#     case _:
#         print("You're gona mad brother ")
        

# number1(a)
# number2(b)
a = float(input("enter the value of 1st input : "))
b = float(input("enter the value of 2ndt input : "))

def calculator(): 
    
    def show_optoin():
        return """
            1. summation
            2. substraction
            3. multiplicatoin
            4. divison
    """
    print(show_optoin())

    i = int(input("Enter what do you want to do : "))
    match i:
        case 1:
            print("The summation is : ",a+b)
        case 2:
            print("The subtraction is : ",a-b)
        case 3:
            print("The multiplication is : ",a*b)
        case 4:
            print("The division is : ",a/b)

    reply = input("you got the right answer..?? say yes or no just -> ")

    match reply:
        case "yes":
            print("thank you so much for the reply")
        case "no":
            print("I'm sorry, lets try again")
            calculator();
        case _:
            print("You're gona mad brother ")

calculator()