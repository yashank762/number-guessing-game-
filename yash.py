import random
x=random.randit(1.100)
attempts=0
while(true):
  num=int(input("enter any random number between 1 to 100: "))
  attempts=attempts+1
  if x>num:
    print("target no is so high")
  elif x<num:
    print("target no. is low")
  elif x==num:
    print("badhai hoo!!!,you guessed the correct number in ",attempts,"th attempt")
    break
