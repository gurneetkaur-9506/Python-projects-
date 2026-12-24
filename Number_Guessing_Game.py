import random 
top_of_range = input("Enter a number = ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)

    if top_of_range <= 0 :
        print("ohh! Please type a number greater than 0 ")
        quit()
else :
    print("Please enter a number!!")   
    quit()    

print("okay! I select a number , Now you ")
random_number = random.randint(0 , top_of_range) # ---> randint add both first and last digits as well .

guesses = 0 

while True:
    guesses += 1     
    user_guess = input("Make a guess: ")

    if user_guess.isdigit():
        user_guess = int(user_guess)
    else :
        print("Please enter a number!!")   
        continue

    if user_guess == random_number:
        print("Yah!! You got this :)") 
        break
    else :
        print("Oops! You got wrong :(" )
        if user_guess > random_number:
            print("Ahh! Think quit a lower number ")
        else:
            print("hmm... Think quit a higher number")
        

print(f"You guess that number in {guesses} guesses")