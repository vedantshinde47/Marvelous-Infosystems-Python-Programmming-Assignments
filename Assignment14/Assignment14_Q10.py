largest_no = lambda a, b, c : a if a > b and a > c else b if b > c else c

def main():
    a = int(input("enter first number :"))
    b = int(input("enter second number :"))
    c = int(input("enter third number :"))
    ans = largest_no(a,b,c)
    print("largest number is :",ans)

if __name__ == "__main__":
    main()