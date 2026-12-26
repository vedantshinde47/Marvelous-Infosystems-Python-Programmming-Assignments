from functools import reduce

min = lambda a, b : a if a < b else b

def main():
    data = []
        
    n= int(input("enter the no of values you want:"))

    for i in range(n):
        values = int(input())
        data.append(values)

    rdata = reduce(min, data)

    print(rdata)

    
if __name__ == "__main__":
    main()  