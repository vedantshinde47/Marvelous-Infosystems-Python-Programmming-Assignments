def add_list(no):

    data = []

    for i in range(no):
        num = int(input("enter the values :"))
        data.append(num)

    sumation = 0

    for n in data:
        
        sumation = sumation + n

    return sumation


def main():

    a = int(input("enter the number of elements: "))

    ans = add_list(a)

    print("addition of elements in list is :",ans)


if __name__ == "__main__":
    main()