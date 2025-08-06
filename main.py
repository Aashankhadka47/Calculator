from art import logo
print(logo)
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1 / n2


operations = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide
}

# print(operations["-"](4,2))
def calculator():
    should_continue = True
    num1 = float(input("Enter first number: "))

    while should_continue:
        for symbol in operations:
            print(symbol)
        symbol_operator = input("Enter operation : ")
        num2 = float(input("Enter next number: "))
        result = operations[symbol_operator](num1,num2)
        print(f"{num1} {symbol_operator} {num2} = {result}")
        wish = input(f"Type 'y' to continue with {result} or type 'n' to start new calculation")
        if wish == "y":
            num1 = result
        else:
            should_continue = False
            print("\n" *200)
            calculator()
calculator()


