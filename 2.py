# # my_list = list(range(0, 11, 2))
# # print(my_list)

# from posixpath import split


# # st = ' Sam print only the words that start with s in this sentence'
# # for word in st.split():
# #     if word[0].lower() == 's':
# #         print(word)

# for x in range(0,51):
#     if x%3 == 0:
#         print(x)

# st = 'Print every word in this sentence that has an even number of letters'
# for word in st.split():
#     if len(word)%2 == 0:
#         print(word + ' -- even')

# x = list(range(0,101))
# for num in x :
#     if num%3 == 0 and num%5 == 0:
#         print('FizzBuzz')
#     elif num%5 == 0:
#         print('Buzz')
#     elif num%3 == 0:
#         print('Fizz')
#     else:
#         print(num)    

# st = 'Create a list of the first letters of every word in this string'

# first_letters = [word[0] for word in st.split()]
# print(first_letters)

import random

num = random.randint(1,100)

print("WELCOME TO GUESS ME!")
print("I'm thinking of a number between 1 and 100")
print("If your guess is more than 10 away from my number, I'll tell you you're COLD")
print("If your guess is within 10 of my number, I'll tell you you're WARM")
print("If your guess is farther than your most recent guess, I'll say you're getting COLDER")
print("If your guess is closer than your most recent guess, I'll say you're getting WARMER")
print("LET'S PLAY!")

guesses = [0]

while True:
    
    guess = int(input("I'm thinking of a number between 1 and 100.\n  What is your guess? "))
    
    if guess < 1 or guess > 100:
        print('OUT OF BOUNDS! Please try again: ')
        continue
        
    break

while True:

    # we can copy the code from above to take an input
    guess = int(input("I'm thinking of a number between 1 and 100.\n  What is your guess? "))
    
    if guess < 1 or guess > 100:
        print('OUT OF BOUNDS! Please try again: ')
        continue
    
    # here we compare the player's guess to our number
    if guess == num:
        print(f'CONGRATULATIONS, YOU GUESSED IT IN ONLY {len(guesses)} GUESSES!!')
        break
        
    # if guess is incorrect, add guess to the list
    guesses.append(guess)
    
    # when testing the first guess, guesses[-2]==0, which evaluates to False
    # and brings us down to the second section
    
    if guesses[-2]:  
        if abs(num-guess) < abs(num-guesses[-2]):
            print('WARMER!')
        else:
            print('COLDER!')
   
    else:
        if abs(num-guess) <= 10:
            print('WARM!')
        else:
            print('COLD!')