def result(no):
    if(no >= 75):
        return 'distinction'
    elif(no >= 60):
        return 'first class'
    elif(no >= 50):
        return "first class"
    else:
        return "fail"

def main():
    value = int(input("enter marks : "))
    ans = result(value)
    print("result is : ",ans)

if __name__ == "__main__":
    main()