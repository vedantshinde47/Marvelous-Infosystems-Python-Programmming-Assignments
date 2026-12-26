cube = lambda no : no * no * no

def main():
    value = int(input("enter the number: "))
    result = cube(value)
    print("the cube of numberis : ",result)

if __name__ == "__main__":
    main()