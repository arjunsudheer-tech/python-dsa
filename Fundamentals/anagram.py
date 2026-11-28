word1 = input("Enter the string : ").lower()
word2 = input("Enter the string : ").lower()

if sorted(word1) == sorted(word2):
  print('Anagram')
else:
  print('Not anagram')