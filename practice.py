# use for, .split(), and if to create a statement that will print out words that start with 's':
st = "Print only the words that start with s in this sentence"
for word in st.split():
    if word.startswith('s'):
        print(word)

# Use range() to print all the even numbers from 0 to 10.
x = range(0,11,2)
print(list(x))

# Use a list comprehension to create a list of all numbers between 1 and 50 that are divisible by 3.
for num in range(1,51):
    if num % 3 == 0:
        print(num)

# Go through the string below and if the length of a word is even print "even!"
st = "Print every word in this sentence that has an even number of letters"
for word in st.split():
    if len(word) % 2 == 0:
        print(f"{word} is even!") #or print(word + " is even!") 

#write a program that prints the integers from 1 to 100. But for multiples of three print "Fizz"
#  instead of the number, and for the multiples of five print "Buzz". For numbers which are multiples
#  of both three and five print "FizzBuzz".        
for num in range(1,101):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)      

# Use List Comprehension to create a list of the first letters of every word in the string below:
st = "Create a list of the first letters of every word in this string"
first_letters = [word[0] for word in st.split()]
print(first_letters)

#write a function that returns the lesser of two given numbers if both numbers are even,
#  but returns the greater if one or both numbers are odd
# lesser_of_two_evens(2,4) --> 2
# lesser_of_two_evens(2,5) --> 5
def lesser_of_two_evens(a,b):
    if a % 2 == 0 and b % 2 == 0:
        return min(a,b)
    else:
        return max(a,b)

print(lesser_of_two_evens(2,4))
print(lesser_of_two_evens(2,5))


#wrie a function that takes a two-word string and returns True if both words begin with the same letter
# animal_crackers('Levelheaded Llama') --> True
# animal_crackers('Crazy Kangaroo') --> False
def animal_crackers(text):
    wordlist = text.split()
    if wordlist[0][0].lower() == wordlist[1][0].lower():
        return True
    else:
        return False

print(animal_crackers('Levelheaded Llama'))
print(animal_crackers('Crazy Kangaroo'))


#given two integers, return True if the sum of the integers is 20 or if one of the integers is 20. If not, return False
# makes_twenty(20,10) --> True
# makes_twenty(12,8) --> True
# makes_twenty(2,3) --> False
def makes_twenty(n1,n2):
    if n1 + n2 == 20 or n1 == 20 or n2 == 20:
        return True
    else:
        return False
    
print(makes_twenty(20,10))
print(makes_twenty(12,8))


#write a function that capitalizes the first and fourth letters of a name
# old_macdonald('macdonald') --> 'MacDonald'
def old_macdonald(name):
    if len(name) < 4:
        return 'name is too short'
    else:
        return name[:3].upper() + name[3:].upper()

print(old_macdonald('macdonald'))


#given a sentence, return a sentence with the words reversed
# master_yoda('I am home') --> 'home am I'
# master_yoda('We are ready') --> 'ready are We'
def master_yoda(text):
    return ' '.join(text.split()[::-1])

print(master_yoda('I am home'))
print(master_yoda('We are ready'))


#given an integer n, return True if n is within 10 of either 100 or 200
# almost_there(90) --> True
# almost_there(104) --> True
# almost_there(150) --> False
# almost_there(209) --> True
def almost_there(n):
    if n in range(90,111) or n in range(190,211):
        return True
    else:
        return False

print(almost_there(90))
print(almost_there(104))
print(almost_there(150))
print(almost_there(209))


#given a list of ints, return True if the array contains a 3 next to a 3 somewhere.
# has_33([1, 3, 3]) --> True
# has_33([1, 3, 1, 3]) --> False
# has_33([3, 1, 3]) --> False
def has_33(nums):
    for i in range(len(nums) - 1):
        if nums[i] == 3 and nums[i+1] == 3:
            return True
    return False

print(has_33([1, 3, 3]))
print(has_33([1, 3, 1, 3]))
print(has_33([3, 1, 3]))


#given a string, return a string where for every character in the original there are three characters
# paper_doll('Hello') --> 'HHHeeellllllooo'
# paper_doll('Mississippi') --> 'MMMiiissssssiiippppppiii'
def paper_doll(text):
    for i in text:
        print(i*3, end='')

paper_doll('Hello')
paper_doll('Mississippi')


#given three integers between 1 and 11, if their sum is less than or equal to 21, 
# return their sum. If their sum exceeds 21 and there's an eleven, reduce the total sum by 10.
#  Finally, if the sum (even after adjustment) exceeds 21, return 'BUST'
# blackjack(5,6,7) --> 18
# blackjack(9,9,9) --> 'BUST'
# blackjack(9,9,11) --> 19
def blackjack(a,b,c):
    if a + b + c <= 21:
        return a + b + c
    elif a + b + c > 21 and 11 in [a,b,c]:
        return a + b + c - 10
    else:
        return 'BUST'

print(blackjack(5,6,7))
print(blackjack(9,9,9))
print(blackjack(9,9,11))


#return the sum of the numbers in the list, except ignore sections of numbers starting with a 6 and 
# extending to the next 7 (every 6 will be followed by at least one 7). Return 0 for no numbers.
# summer_69([1, 3, 5]) --> 9
# summer_69([4, 5, 6, 7, 0])
# summer_69([2, 1, 6, 9, 7, 11])
def summer_69(arr):
    if 6 in arr and 9 in arr:
        sum = 0
        add = True
        for i in arr:
            if i == 6:
                add = False
            elif i == 9:
                add = True
            elif add:
                sum += i
        return sum
    else:
        return sum(arr) 
    
print(summer_69([1, 3, 5]))
print(summer_69([4, 5, 6, 7, 0]))
print(summer_69([2, 1, 6, 9, 7, 11]))


#write a function that checks if a string contains a 007 in order
#spy_game([1,2,4,0,0,7,5]) --> True
#spy_game([1,0,2,4,0,5,7]) --> true
#spy_game([1,7,2,0,4,5,0]) --> False
def spy_game(nums):

    code = [0,0,7,'x']
    
    for num in nums:
        if num == code[0]:
            code.pop(0)   # code.remove(num) also works
       
    return len(code) == 1

print(spy_game([1,2,4,0,0,7,5]))
print(spy_game([1,0,2,4,0,5,7]))
print(spy_game([1,7,2,0,4,5,0]))


#write a function that returns the number of prime numbers that exist up to and including a given number
# count_primes(100) --> 25
def count_primes(num):
    primes = [2]
    x = 3
    if num < 2:  # for the case of num = 0 or 1
        return 0
    while x <= num:
        for y in range(3,x,2):  # test all odd factors up to x-1
            if x%y == 0:
                x += 2
                break
        else:
            primes.append(x)
            x += 2
    print(primes)
    return len(primes)

print(count_primes(100))



#write a function that computes the volume of a sphere given its radius
def vol(rad):
    return (4/3) * 3.14 * (rad ** 3)
print(vol(2))


#write a function that checks whether a number is in a given range (inclusive of high and low)
def ran_check(num,low,high):
    if num in range(low, high+1):
        print('{} is in the range between {} and {}'.format(num, low, high))
    else:
        print('the number is out of range')    

print(ran_check(5,2,7))


#write a function that accepts a string and calculates the number of upper case letters and lower case letters
def up_low(s):
    d = {'upper':0, 'lower':0}
    for c in s:
        if c.isupper():
            d['upper'] += 1
        elif c.islower():
            d['lower'] += 1
        else:
            pass
    print('Original String: {}'.format(s))
    print('No. of Upper case characters: {}'.format(d['upper']))
    print('No. of Lower case characters: {}'.format(d['lower']))

s = 'Hello Mr. Rogers, how are you this fine Tuesday?'
print(up_low(s))



#write a function that takes a list and returns a new list with unique elements of the first list
#simple_set([1,2,3,3,3,3,4,5]) --> {1, 2, 3, 4, 5}
def unique_list(lst):
    x = []
    for a in lst:
        if a not in x:
            x.append(a)
    return x

print(unique_list([1,2,3,3,3,3,4,5]))



#write a function to multiply all numbers in a list
# multiply_list([1,2,3,-4]) --> -24
def multiply_list(lst):
    result = 1
    for a in lst:
        result *= a
    return result

print(multiply_list([1,2,3,-4]))


#write a function that checks whether a word or phrase is palindrome or not
def palindrome(s):
    if s == s[::-1]:
        return True
    else:        
        return False
    
palindrome('helleh')


#write a python function to check whether a string is pangram or not. (Assume the string passed in does not have any punctuation)
import string

def ispangram(str1, alphabet=string.ascii_lowercase): 
    alphaset = set(alphabet)  
    str1 = str1.replace(" ",'')
    str1 = str1.lower()
    str1 = set(str1)
    return str1 == alphaset

print(ispangram("The quick brown fox jumps over the lazy dog"))


