def reverse(no):
    reverse_no= 0
    while(no>0):
        remainder = no % 10 
        reverse_no = reverse_no * 10 + remainder
        no = no // 10
    return reverse_no


def main():
    value = int(input("enter the value :"))
    ans = reverse(value)
    print(ans)

if __name__ == "__main__":
    main()
