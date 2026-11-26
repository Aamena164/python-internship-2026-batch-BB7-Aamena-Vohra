# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     result = a / b

# except ValueError:
#     print("Invalid input")

# print("Result:", result)


try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

except ZeroDivisionError:
    print("Invalid input")
    
except ValueError:
     print("Invalid input")
    

print("Result:", result)

#To Know wheter b is zero to show it as error ZeroDivisionError should be used
