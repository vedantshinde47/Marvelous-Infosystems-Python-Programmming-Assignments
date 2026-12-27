def check(no):
    if(no>0):
        print("postive number")
    elif(no<0):
        print("negative number")
    else:
        print("zero")

def main():
    value = int(input("enter the number :"))
    check(value)

if __name__ == "__main__":
    main()
    