def add (x , y):
    return x+y
def subtract (x ,y ):
    return x-y
def divide (x , y):
    if y == 0:
        return "error"
    else :
        return x/y
    
def multiply (x , y):
    return x*y
def calculator ():
    print("select operator:")
    print("1.addition")
    print("2.subtract")
    print("3.divide")
    print("4.multiply")
    while True:
        choice = input ("enter choices: 1 , 2, 3 , 4")
        if choice in ("1","2","3","4"):
            num1 = int(input("enter first number"))
            num2 = int(input("enter second number"))
            
            if choice == "1":
                print(f"{num1} + {num2} = {add(num1,num2)}")
            if choice == "2":
                print(f"{num1} - {num2} = {subtract(num1,num2)}")
            if choice == "3":
                print(f"{num1} / {num2} = {divide(num1,num2)}")
            if choice == "4":
                print(f"{num1} * {num2} = {multiply(num1,num2)}")
        next_calculation = input("Do you want to perform another calculation? (yes/no):")
        if next_calculation.lower() != 'yes':
            break
    print("exit calculation")
calculator()