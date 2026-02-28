import random
import time 


number = random.randint(1, 50)

def start():
    print("Welcome to the Number Guessing Game!")
    user_name = input("Please enter your name: ")
    print("Hi, " + user_name + ", lets play the game")
    if (number%2==0):
       x = "  even"
    else:
       x = " odd"
    print("The number is an " + x + " number")  
    time.sleep(5)
    print("lets start")

def pick():
    guesses = 0


    while guesses < 6:
       time.sleep(10)
       enter = int(input("guess: "))   

       try:
          
        guess = int(enter)

           
        if guesses <= 50 and guesses >= 1:
               guesses= guesses + 1 
               if guess<number:
                  print("It is too low")
               if guess>number:
                  print("It is too high") 
               if guess != number:
                 time.sleep(5)
                 print("try again")

               if guess == number:
                  break
               
    if guess>50 or guess<1:
       print("Are you dumb?😂 the range is between 1 and 50 ")
       time.sleep(10)
    
    
except: #if a number wasn't entered


print("I don't think that "+enter+" is a number. Sorry")


    if guess == number:

          guesses = str(guesses)
 
    print('Good job, {}! You guessed my number in {} guesses!'.format(user_name, guesses))

    if guess != number:

    print('Nope. The number I was thinking of was ' + str(number))

    playagain="yes"

    while playagain=="yes" or playagain=="y" or playagain=="Yes":

     intro()

     pick()

    print("Do you want to play again?")

    playagain=input()








