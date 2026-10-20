num = int(input('Enter the number : '))

temp = num
rev = 0

while num > 0:
  rem = num % 10
  rev = rev + (rem * rem * rem)
  num = num // 10

if temp == rev:
  print('Armstrong number')
else:
  print('Not Armstrong number')