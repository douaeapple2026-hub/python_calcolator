print("—— Calculator ——")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
print()
print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Power (**)")
print("6. Exit (Close the program)")
print()
choice = input("Choose (1/2/3/4/5/6): ")

if choice == '1':
    result = num1 + num2
    print("The result is:", result)
elif choice == '2':
    result = num1 - num2
    print("The result is:", result)
elif choice == '3':
    result = num1 * num2
    print("The result is:", result)
elif choice == '4':
    if num2 == 0:
        print("Error: You cannot divide by 0!")
    else:
        result = num1 / num2
        print("The result is:", result)
elif choice == '5':
    result = num1 ** num2
    print("The result is:", result)
elif choice == '6':
    print("Goodbye!")
else:
    print("Error! Please restart the program and try again.")
