def sum(no):
    ans = 0
    for i in range(1,no+1):
        ans = ans + i
    return ans

def main():
    value = int(input("enter the value:"))
    sumation = sum(value)
    print(f"the sumation of first N naturals numbers upto {value} is :",sumation)

if __name__ == "__main__":
    main()