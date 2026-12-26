is_even = lambda no : True if no % 2 == 0 else False

def main():
    a = int(input("enter a number: "))
    result = is_even(a)
    print(result)

if __name__ == "__main__":
    main()