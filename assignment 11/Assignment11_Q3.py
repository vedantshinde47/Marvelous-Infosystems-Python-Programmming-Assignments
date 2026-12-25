def sumation(no):
    ans = 0
    while(no>0):
        remainder = no % 10 
        ans = ans + remainder
        no = no // 10
    return ans


def main():
    value = int(input("enter the value :"))
    total = sum(value)
    print(total)

if __name__ == "__main__":
    main()
