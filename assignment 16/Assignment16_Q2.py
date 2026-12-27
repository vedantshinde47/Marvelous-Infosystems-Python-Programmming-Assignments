def chknum(no):
    if(no % 2== 0):
        print("even number")
    else:
        print("odd number") 

def main():
    value = int(input("enter value :"))
    chknum(value)

if __name__ == "__main__":
    main()
    