def add(no1, no2):
    return no1 + no2

def subtract(no1, no2):
    return no1 - no2

def multiply(no1, no2):
    return no1 * no2

def divide(no1, no2):
    if(no1>no2):
        return no1 / no2
    else:
        return "not defined"

def main():
    value1 = int(input("enter value of first number :"))
    value2 = int(input("enter value of first number :"))

    addition = add(value1, value2)
    print("addition of two numbers is :", addition)

    subtraction = subtract(value1, value2)
    print("subtraction of two numbers is :", subtraction)

    multiplication = multiply(value1, value2)
    print("multiplication of two numbers is :", multiplication)

    division = divide(value1, value2)
    print("division of two numbers is :", division)


if __name__ == "__main__":
    main()