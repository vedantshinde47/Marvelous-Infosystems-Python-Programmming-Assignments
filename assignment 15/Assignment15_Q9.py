from functools import reduce

product = lambda a, b : a * b

def main():
    data = []
        
    n= int(input("enter the no of values you want:"))

    for i in range(n):
        values = int(input())
        data.append(values)

    rdata = reduce(product, data)

    print(rdata)

    
if __name__ == "__main__":
    main()  