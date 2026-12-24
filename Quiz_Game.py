print("WELCOME TO GK QUIZ !")

playing = input("Are you ready to play? (yes/no) ").lower()

if playing == "no":
    quit()

print("Okay!! Lets play :) ")

score = 0

answer = input("1. What is the capital of India? ").lower()
if answer == "delhi":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("2. Which planet is known as the Red Planet? ").lower()
if answer == "mars":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("3. Which is the closest star to Earth? ").lower()
if answer == "sun":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("4. Which is the longest river in India? ").lower()
if answer == "ganga":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("5. How many days are there in a leap year? ").lower()
if answer == "366":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("6. How many days are there in a week? ").lower()
if answer == "7":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("7. How many months are there in a year? ").lower()
if answer == "12":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("8. Which is the hardest natural substance on Earth? ").lower()
if answer == "diamond":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("9. How many planets are in our solar system? ").lower()
if answer == "8":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

answer = input("10. Which festival is known as the festival of colours? ").lower()
if answer == "holi":
    print('Correct!!')
    score += 1
else :
    print("Opps!! its Incorrect")

print(f"SCORE = {score}/10")
percentage = score/10 * 100
print(f"PERCENTAGE = {score/10 * 100}%")

if percentage >= 80:
    print("WELL DONE!!")

elif 70 <= percentage < 80:
    print("GOOD!!")

elif 60 <= percentage < 70:
    print("ALMOST THERE!!")

else:
    print("KEEP PRACTISING!!")