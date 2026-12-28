def prime(no):

     for i in range(2,no):
          if(no % i == 0):
               return False
          
     return True

def main():

     value = int(input("enter the value :"))

     ans = prime(value)

     if(ans == True):
          print("it is a prime number.")
     else:
          print("it is not a prime number.")

if __name__ == "__main__":
    main()