import random
n = random.randint(1,50)
a = -1
guesses=1
while(a != n):
    a = int(input("Guess The Number:"))
    if(a>n):
        print("Lower number please")
        guesses+=1
    elif(a<n):
        print("Higher number please")
        guesses+=1
print(f"You are guessed number {n} correct at {guesses} attempt")        
