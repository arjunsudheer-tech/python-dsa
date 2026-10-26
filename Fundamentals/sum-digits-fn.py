def sum_of_digits(num):
  total = 0
  num = abs(num)
  
  while(num > 0):
    rem = num % 10
    total = total + rem
    num = num // 10
  return total

print(sum_of_digits(1234))
print(sum_of_digits(567))
print(sum_of_digits(900))