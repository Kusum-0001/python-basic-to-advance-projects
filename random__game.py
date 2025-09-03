import random
'''
number = int(input("Enter a number between 10 and 20:"))

comp_number = random.randint(10,20)

if number==comp_number:
    print(f"You Win : {comp_number} ")
else:
    print(f"You Lose : {comp_number} ")    
'''
alpha =input("Enter an alphabet of your choice")  # take inpute from user
alphabets ="abcdefghijklmnopqrstuvwxyz"
comp_number =random.randint(0,25)                 # generates random integer between 0 and 25
alpha = alpha.lower()                             # converts user input in lower case 
comp_alphabet = alphabets[comp_number]            # takes a random alphabet from alphabets  
if alpha==alphabets[comp_number]:                 # equality checking
    print(f"You Win {comp_alphabet} ")
else:
    print(F"You Lose {comp_alphabet:} ")    