def area(l, b):
    area = l * b
    return area


def main():
    length = int(input("enter value of length :"))
    width = int(input("enter value of width :"))
    ans = area(length,width)
    print("area of rectangle is :", ans)

if __name__ == "__main__":
    main()