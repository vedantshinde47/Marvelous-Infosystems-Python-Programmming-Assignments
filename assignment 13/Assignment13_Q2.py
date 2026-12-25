def area(r, pi = 3.14):
    area = 2 * pi * r * r
    return area


def main():
    radius = int(input("enter value of radius :"))
    ans = area(radius)
    print("area of circle is :", ans)

if __name__ == "__main__":
    main()