def table(no):
    print(f"table of the number {no} is :")
    for i in range(1,11):
        ans =  no * i
        print(ans)

def main():
    value = int(input("enter the number to get the table "))
    table(value)

if __name__ == "__main__":
    main()