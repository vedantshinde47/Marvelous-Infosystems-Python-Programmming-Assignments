def frequency(no1, no2):

    data = []

    for i in range(no1):
        num = int(input("enter the values :"))
        data.append(num)

    count = 0
    
    for n in data:
        if(n == no2):
            count = count + 1
        
        
    return count


def main():

    a = int(input("enter the number of elements: "))

    b = int(input("enter the number of which you want to see the frequency :"))

    ans = frequency(a, b)

    print("frequency is :",ans)


if __name__ == "__main__":
    main()