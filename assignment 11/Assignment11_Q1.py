def checkprime(no):
    if(no<=1):
        print("number is not prime")
    else:
        prime = True
        for i in range(2,no):
            if(no % i == 0):
                prime = False
                break
        if prime:
            print("number is prime")              
        else:
            print("number is not prime")

def main():
    
    value = int(input("enter the number :"))
    checkprime(value)

if __name__ == "__main__":
    main()
