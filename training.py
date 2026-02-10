
#import random #provides functions for generating random numbers 

#number = random.randint (1, 12) #generates a random integer

#guess = int(input("Guess a number between 1 and 12:")) #prompts the users to guess the random number

#if guess == number: #Verifies if the user's guess matches the random number
 #   print ("Correct")

#else: #If incorrect match this executes
  #  print ("Incorrect")


print ("Welcome User")

user = input('Name user?: ')
print('User: ', user)

assignment1 = input('Enter homework: ')
score1 = int(input('Enter the score: '))
print('Assignment1: ', assignment1)
print('Score1: ', score1)

assignment2 = input('Enter quiz:')
score2 = int(input('Enter the score: '))
print('Assignment2: ', assignment2)
print('Score: ', score2)

assignment3 = input('Enter lab: ')
score3 = int(input('Enter score: '))
print('Assignment3', assignment3)
print('Score3', score3)

totalscore = score1 + score2 + score3
print('Total of scores')
print('Total: ', totalscore)

averagescore = score1 + score2 + score3 /3
print('Average of scores')
print('Average score: ', averagescore)

print('**SABRI Grade Report**')

print(assignment1)
print(score1)

print(assignment2)
print(score2)

print(assignment3)
print(score3)

print('Total Score')
print(totalscore)

print('Average Score')
print(averagescore)


















