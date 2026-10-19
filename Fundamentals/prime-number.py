num = int(input('Enter the number : '))

flag = 0

if num <= 1:
  print('Not Prime')
else:
  for i in range(2,num):
    if num % i == 0:
      flag = 1
      break

  if flag == 1:
    print('Not Prime')
  else:
    print('Prime')