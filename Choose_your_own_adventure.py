print("=" * 45)
print("       WELCOME TO ADVENTURE LAND!")
print("=" * 45)

name = input("Enter your name: ").strip().upper()

print(f"\nWELCOME {name}!!")
print("Your adventure begins now...\n")

answer = input("""
You are standing on a mysterious road.

LEFT  → Chocolate World 🍫
RIGHT → Icecream World 🍦

Which road would you like to take? (Left/Right): 
""").strip().lower()


# CHOCOLATE WORLD
if answer == "left":

    print("\n🍫 Welcome to Chocolate World!")
    print("You see a huge chocolate river.")

    choice = input("""
    1. Cross the chocolate bridge.
    2. Swim through the chocolate river.

    Enter your choice (1/2): 
    """)

    if choice == "1":

        print("\nYou safely cross the bridge!")
        print("You find a magical chocolate castle.")

        castle = input("""
        1. Open the Golden Door.
        2. Open the Black Door.

        Enter your choice (1/2): 
        """)

        if castle == "1":
            print("\nCongratulations!")
            print("You found the Chocolate Treasure!")
            print("YOU ARE THE CHOCOLATE KING/QUEEN!")

        elif castle == "2":
            print("\nA chocolate monster appears!")
            print("GAME OVER!")

        else:
            print("Invalid choice!")

    elif choice == "2":
        print("\nThe chocolate river is too deep!")
        print("You got stuck. GAME OVER!")

    else:
        print("Invalid choice!")


# ICECREAM WORLD
elif answer == "right":

    print("\n🍦 Welcome to Icecream World!")
    print("You enter a beautiful frozen kingdom.")

    choice = input("""
    1. Climb the Icecream Mountain.
    2. Enter the Icecream Castle.

    Enter your choice (1/2): 
    """)

    if choice == "1":

        print("\nYou discover a mysterious treasure box!")

        box = input("""
        1. Open the treasure box.
        2. Leave it and continue climbing.

        Enter your choice (1/2): 
        """)

        if box == "1":
            print("\nYou found the Golden Icecream!")
            print("YOU ARE THE ICECREAM CHAMPION!")

        elif box == "2":
            print("\nYou reach the top of the mountain!")
            print("YOU WIN!")

        else:
            print("Invalid choice!")

    elif choice == "2":

        print("\nYou enter the Icecream Castle.")
        print("The Ice Queen is waiting for you!")

        queen = input("""
        1. Accept her magical icecream.
        2. Challenge her to a battle.

        Enter your choice (1/2): 
        """)

        if queen == "1":
            print("\nYou receive unlimited icecream!")
            print("HAPPY ENDING!")

        elif queen == "2":
            print("\nThe Ice Queen freezes you!")
            print("GAME OVER!")

        else:
            print("Invalid choice!")

    else:
        print("Invalid choice!")

# INVALID FIRST CHOICE
else:
    print("\nThat's not a valid road!")
    print("You are lost in the mysterious forest.")
    print("GAME OVER!")


print("\n" + "=" * 45)
print(f"THANK YOU FOR PLAYING, {name}!")
print("       ADVENTURE LAND ENDS HERE!")
print("=" * 45)