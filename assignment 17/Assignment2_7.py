def display(no):

     values = []
     for i in range(1,no+1):
          values.append(i)

     for i in range(no):
          print(*values)

def main():

     value = int(input("enter the value :"))

     display(value)

if __name__ == "__main__":
    main()