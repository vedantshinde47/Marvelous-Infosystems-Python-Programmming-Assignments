square = lambda no : no ** 2

def main():

    data = []
    
    n= int(input("enter the no of values you want:"))
    
    for i in range(n):
        values = int(input())
        data.append(values)

    mdata = map(square, data)

    print(list(mdata))
    
if __name__ == "__main__":
    main()  