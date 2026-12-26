divisible_by5 = lambda no : True if no % 5 == 0 else False

def main():
    a = int(input("enter a number: "))
    result = divisible_by5(a)
    print(result)

if __name__ == "__main__":
    main()