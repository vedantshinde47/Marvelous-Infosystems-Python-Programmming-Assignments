min = lambda no1, no2 : no1 if no1 < no2 else no2

def main():
    a = int(input("enter first number: "))
    b = int(input("enter second number: "))
    result = min(a, b)
    print("the minimum is : ",result)

if __name__ == "__main__":
    main()