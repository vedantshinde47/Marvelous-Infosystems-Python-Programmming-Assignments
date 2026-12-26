even = lambda no : no % 2 == 0 

def main():
    data = []
        
    n= int(input("enter the no of values you want:"))

    for i in range(n):
        values = int(input())
        data.append(values)

    fdata = filter(even, data)

    print(len(list(fdata)))

    
if __name__ == "__main__":
    main()  