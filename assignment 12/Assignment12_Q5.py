def numbers(no):
    for i in range(no,0,-1):
        print(i)

def main():
    value = int(input("enter the value :"))
    numbers(value)

if __name__ == "__main__":
    main()