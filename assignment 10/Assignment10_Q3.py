def factorial(no):
    ans = 1
    for i in range(no,0,-1):
        ans = ans * i
    return ans

def main():
    value = int(input("enter the value :"))
    fact = factorial(value)
    print(f"the value of {value} factorial is:", fact)

if __name__ == "__main__":
    main()