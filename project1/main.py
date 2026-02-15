import random
computer=random.choice([1, 0, -1])
you = input("Enter your choice: ")
youDict={"s": 1,"g": -1,"w": 0}
reverseDict={1:"snake",-1:"gun",0:"water"}
your=youDict[you]
print("you choose",reverseDict[your],"\nComputer choose",reverseDict[computer])

if(computer == your):
    print("its a draw")
else:
    if(computer==1  and your==0 ):  #(computer - your)=1
        print("computer win!")
    elif(computer==-1 and your==1 ): #(computer - your)=-2
        print("compter win!") 
    elif(computer==0 and your==1 ): #(computer - your)=-1
        print("you win!")    
    elif(computer==1 and your==-1 ): #(computer - your)=2
        print("you win!")    
    elif(computer==-1 and your==0 ): #(computer - your)=-1
        print("you win!") 
    elif(computer==0 and your==-1 ): #(computer - your)=1
        print("computer win!")
    else:
        print("something went wrong") 
        
         

''' if((computer - your)==1 or (computer - your)==-2)
        print("computer win!")
        else:
            print("You win!")  '''        
   




 