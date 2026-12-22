# Check a phrase for a palindrome 

phrase = input("Enter your phrase: ") 

phrase = phrase.lower()
phrase = "".join(phrase.split()) 

rev_phrase = phrase[::-1] 

if phrase: 
    print(phrase) 
    if phrase == rev_phrase: 
        print("The phrase is a palindrome.") 
    else: 
        print("The phrase is not a palindrome.") 
else: 
    print("No text entered.") 