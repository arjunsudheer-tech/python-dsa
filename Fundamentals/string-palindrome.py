word = input("Enter the string : ")
reverse = ''

for char in word:
  reverse = char + reverse
  
if word == reverse:
  print('String is a palindrome')
else:
  print('String is not a palindrome')


  