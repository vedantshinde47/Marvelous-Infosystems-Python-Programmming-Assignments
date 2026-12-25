def perfect_no(no):
    no1 = no
    total = 0
    for i in range(1,no):
        if(no % i == 0):
            total = total + i

    if(total == no1):
        return "is perfect number"
    else:
        return "not a perfect number"

def main():
    value = int(input("enter the value :"))
    ans = perfect_no(value)
    print(ans)

if __name__ == "__main__":
    main()