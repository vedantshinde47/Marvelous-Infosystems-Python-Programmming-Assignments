def is_palindrome(no):
    digit = no
    reverse_no= 0
    while(no>0):
            remainder = no % 10 
            reverse_no = reverse_no * 10 + remainder
            no = no // 10
    
    if(digit == reverse_no):
         return True
    else:
        return False
    
def main():
    value = int(input("enter the value:"))
    ans = is_palindrome(value)
    if(ans == True):
         print("is palindrome")
    else:
         print("not palindrome")

if __name__ == "__main__":
    main()