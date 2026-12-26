max = lambda no1, no2 : no1 if no1 > no2 else no2

def main():
    a = int(input("enter first number: "))
    b = int(input("enter second number: "))
    result = max(a, b)
    print("the maximum is : ",result)

if __name__ == "__main__":
    main()