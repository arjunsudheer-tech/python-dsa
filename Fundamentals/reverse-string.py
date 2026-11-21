word = input('Enter the word : ')
reverse = ''

for char in word:
  reverse = char + reverse

print(reverse)