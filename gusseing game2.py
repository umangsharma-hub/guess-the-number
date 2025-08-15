# Welcome to the number guessing game
#you have five chance to guess the correct number
#please select the difficulty level
# easy level    =(10 chances)
# medium level  =(5 chances)
# hard level    =(3 chances )
# num=int(input("enter number for guessing = "))
# guess_num=int(input("enter number between 1 to 100 = "))
# level=input("enter difficulty level = ")
# print(f"great! you select the {level} difficulty level")
# while ():
print("let's start the game")
level=input("enter difficulty level = ")
num=int(input("enter number for guessing = "))
guess_num=int(input("enter number between 1 to 100 = "))
# while(guess_num):
#    print("")
  # level=input("enter difficulty level = ")
if guess_num>num:
    print("greatest")
elif guess_num<num:
    print("smallest")
elif guess_num==num:
    print("congratulation you are win ")
elif guess_num>num:
    print("greatest")
elif guess_num<num:
    print("smallest")
print("please try again ")
# i=i+1
