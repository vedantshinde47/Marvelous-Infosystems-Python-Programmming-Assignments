def factors(no):
    for i in range(1,no+1):
        if(no % i == 0):
            print(i)
        else:
            pass

def main():
    value = int(input("enter the value :"))
    factors(value)

if __name__ == "__main__":
    main()