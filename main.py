'''
ROCK=1
PAPER=-1
scissors=0
'''
import random
computer = random.choice([-1,0,1])
youstr=input("Enter your choice [r, p, s ] : ")
youdict = {"r" :1,"p":-1,"s":0 }
reversedict = {1:"rock 🪨", -1:"paper 📄",0:"scissors ✂️"}
you = youdict[youstr]
print(f"YOU CHOOSE {reversedict[you]}\nCOMPUTER CHOOSE {reversedict[computer]}")
if(computer==you):
    print("\tITS DRAW🤝")
else:
    if(computer== 1 and you ==-1):
        print("\tYOU WIN🥳🎉!!")
    elif(computer== 1 and you ==0):
        print("\tYOU LOOSE😫!!")
    elif(computer== -1 and you ==1):
        print("\tYOU LOOSE😫!!")
    elif(computer== -1 and you ==0):
        print("\tYOU WIN🥳🎉!!")
    elif(computer== 0 and you ==1):
        print("\tYOU LOOSE😫!!")
    elif(computer== 0 and you ==-1):
        print("\tYOU WIN🥳🎉!!")
print("THANK YOU🙏!!\n\tPLAY AGAIN👾!")        