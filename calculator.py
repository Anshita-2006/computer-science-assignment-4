print("----Welcome to my calculator-----")
num1 = int(input("Enter a first number : "))
num2 = int(input("Enter a second number : "))

op = input("choose operation (+, -, *, /,): ")

if(op=='+'):
    result= num1 + num2
elif(op== '-'):
    result= num1 - num2
elif(op == '*'):
    result= num1 * num2
elif(op == '/'):
    if num2 == 0:
            print("Error: Cannot divide by zero.")
    result= num1 / num2

    print(f"Result: {result}\n")

