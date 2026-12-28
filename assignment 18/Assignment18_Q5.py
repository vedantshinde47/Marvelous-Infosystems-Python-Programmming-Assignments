from MarvellousNum import chkprime

def listprime():

    no = int(input("enter the number of elements: "))

    data = []

    for i in range(no):
        num = int(input("enter the values :"))
        data.append(num)

    sumation = 0

    for n in data:
        ans = chkprime(n)
        if(ans == True):
            sumation = sumation + n
    
    return sumation

def main():
    
    ans = listprime()
    print(ans)

if __name__ == "__main__":
    main()