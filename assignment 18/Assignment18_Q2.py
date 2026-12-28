def maximum(no):

    data = []

    for i in range(no):
        num = int(input("enter the values :"))
        data.append(num)

    for n in data:
        max = 0
        if(max<n):
            max = n
        
    return max


def main():

    a = int(input("enter the number of elements: "))

    ans = maximum(a)

    print("maximum is :",ans)


if __name__ == "__main__":
    main()