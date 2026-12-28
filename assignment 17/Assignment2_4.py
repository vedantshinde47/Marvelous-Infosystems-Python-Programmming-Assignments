def add_factors(no):

     values = []
     for i in range(1, no):
          if(no % i == 0):
               values.append(i)

     ans = 0 
     for no in values:
          ans = ans + no  
     
     return ans       


def main():

     value = int(input("enter the value :"))

     ans = add_factors(value)

     print(ans)

if __name__ == "__main__":
    main()