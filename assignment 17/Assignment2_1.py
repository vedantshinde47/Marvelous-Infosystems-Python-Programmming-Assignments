from Arithmetic import *

def main():

    no1 = int(input("enter first number :"))
    no2 = int(input("enter second number :"))

    addition = Add(no1, no2)
    print("addition of two numbers is :",addition)

    subtraction = Sub(no1, no2)
    print("subtraction of two numbers is :",subtraction)

    multiplication = Mult(no1, no2)
    print("multiplication of two numbers is :",multiplication)

    division = Div(no1, no2)
    print("division of two numbers is :",division)

if __name__ == "__main__":
    main()