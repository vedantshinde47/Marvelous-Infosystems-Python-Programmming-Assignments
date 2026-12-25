def binary(no):
    binary_no= 0
    while(no>0):
        remainder = no % 2 
        binary_no = binary_no * 10 + remainder
        no = no // 2
    
    binary_no1 = 0
    while(binary_no > 0):
        place = binary_no % 10 
        binary_no1 = binary_no1 * 10 + place
        binary_no = binary_no // 10
    return binary_no1


def main():
    value = int(input("enter the value :"))
    ans = binary(value)
    print(ans)

if __name__ == "__main__":
    main()
