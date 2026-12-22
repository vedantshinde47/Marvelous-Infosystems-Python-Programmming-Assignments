def odd(no):
    for i in range(1,no+1):
        if(i % 2 == 1):
            print(i)
        else:
            pass

def main():
    value = int(input("enter the value :"))
    odd(value)

if __name__ == "__main__":
    main()