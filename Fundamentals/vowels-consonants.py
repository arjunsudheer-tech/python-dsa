word = input("Enter the string : ")
vowels = 0
consonants = 0

for char in word.lower():
  if char in "aeiou":
    vowels += 1
  elif char.isalpha():
    consonants += 1
    
print('Vowels: ',vowels)
print('Consonants: ',consonants)