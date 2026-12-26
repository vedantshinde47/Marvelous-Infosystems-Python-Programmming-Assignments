divide = lambda no : no if no % 3 == 0 and no % 5 == 0 else None

def main():
    data = []
        
    n= int(input("enter the no of values you want:"))

    for i in range(n):
        values = int(input())
        data.append(values)

    fdata = filter(divide, data)

    print(list(fdata))

    
if __name__ == "__main__":
    main()  