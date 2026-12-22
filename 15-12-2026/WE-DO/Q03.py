# Count Vowels and Consonants 

str1 = "Python Program" 

vowels = 0 
consonants = 0 

for char in str1: 
    if char in {'a', 'e', 'i', 'o', 'u'}: 
        vowels += 1 
    else:
        if char != ' ': 
            consonants += 1

print("Consonants Count:", consonants)
print("Wowels Count:", vowels)