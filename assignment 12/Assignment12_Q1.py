def vowel(value):
     if(value == 'a'):
          return True
     elif(value == 'e'):
          return True
     elif(value == 'i'):
          return True
     elif(value == 'o'):
          return True
     elif(value == 'u'):
          return True     
     else:
          return False
     
def main():
    
     value = input("enter a character :")
     ans = vowel(value)
     if(ans == True):
          print("is vowel")
     else:
          print("not vowel")
             
if __name__ == "__main__":
     main()