num = int(input('Enter the number : '))
count = 0

if num == 0:
  count = 1

while num > 0:
  count += 1
  num = num // 10

print('Count : ',count)