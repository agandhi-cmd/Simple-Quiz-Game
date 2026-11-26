print("Welcome to my book quiz!")
playing = input("Do you want to play? ")
if playing.lower() != "yes":
    quit()
print("Okay let's play! :)")
score = 0
answer = input("What is the first book in the shatter me series? ")
if answer.lower() == "shatter me":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Who wrote Harry potter?")
if answer.lower() == "jk rowlings":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What year did the first hunger games book come out? ")
if answer.lower() == "2008":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
    
answer = input("Are books awesome? ")
if answer.lower() == "yes":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
    
answer = input("Who is the main character of Percy Jackson? ")
if answer.lower() == "percy jackson":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

print ("You got " + str(score) + " questions correct!")
print ("You got " + str((score/ 5) * 100) + "%.")
