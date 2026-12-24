import random 

user_win = 0
computer_win = 0 

options = [ "r" , "p" , "s"]

while True :
    user_input = input('''Please select :-
    r/R : rock
    p/P : paper
    s/S : scissor
    or type q for Quit the game.  
    
    you select - ''').lower()
    if user_input == "q":
        break

    if user_input not in options :
        print ("Please enter valid input")
        continue

    random_number = random.randint(1 , 3)
    computer_pick = options[random_number]
    print("computer_pick" , computer_pick)

    if user_input == 'r' and computer_pick == 's':
        print("YOU WON!")
        user_win += 1
        continue
    elif user_input == 'p' and computer_pick == 'r':
        print("YOU WON!")
        user_win += 1
        continue
    elif user_input == 's' and computer_pick == 'p':
        print("YOU WON!")
        user_win += 1
        continue
    elif user_input == 's' and computer_pick == 's':
            print("Drow!")
            user_win += 1
            continue
    elif user_input == 'p' and computer_pick == 'p':
                print("Drow!")
                user_win += 1
                continue
    elif user_input == 'r' and computer_pick == 'r':
                print("Drow!")
                user_win += 1
                continue
    else:
        print("COMPUTER WON!")
        computer_win += 1
        continue

print("ohh! you wanna quit then - ")
print(f"you won {user_win} times")
print (f"computer won {computer_win} times")
print("Goodbye!!")

  