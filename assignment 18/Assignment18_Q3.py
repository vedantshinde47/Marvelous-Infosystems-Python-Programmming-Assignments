def minimum(no):

    data = []

    for i in range(no):
        num = int(input("enter the values :"))
        data.append(num)

    for n in data:
        min = n
        if(min>n):
            min = n
        
    return min


def main():

    a = int(input("enter the number of elements: "))

    ans = minimum(a)

    print("minimum is :",ans)


if __name__ == "__main__":
    main()