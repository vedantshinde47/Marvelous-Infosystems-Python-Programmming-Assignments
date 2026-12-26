five_letter = lambda a : a if len(a) > 5 else None

def main():
    data = []
        
    n= int(input("enter the no of values you want:"))

    for i in range(n):
        values = input("enter string: ")
        data.append(values)

    fdata = filter(five_letter, data)

    print(list(fdata))

    
if __name__ == "__main__":
    main()  