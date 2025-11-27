while True:
    print("\n--- CALCULATOR ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    n = int(input("Enter:"))
    if n == 5:
        print("Exit")
        break
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if n == 1:
        print("Result =", a + b)
    elif n == 2:
        print("Result =", a - b)
    elif n == 3:
        print("Result =", a * b)
    elif n == 4:
        if b == 0:
            print("Error: Division by zero!")
        else:
            print("Result =", a / b)
