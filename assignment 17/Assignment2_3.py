def factorial(no):
     ans = 1
     for i in range(no,0,-1):
          ans = ans * i
     return ans


def main():

     value = int(input("enter the value :"))

     ans = factorial(value)

     print(ans)

if __name__ == "__main__":
    main()