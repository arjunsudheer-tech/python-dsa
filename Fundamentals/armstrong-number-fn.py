def is_armstrong(num):
  if num < 0:
    return False
  
  temp = num
  total = 0
  digits = len(str(num))

  while num > 0:
    rem = num % 10
    total = total + (rem ** digits)
    num = num // 10

  if temp == total:
    return True
  else:
    return False


print(is_armstrong(153))
print(is_armstrong(370))
print(is_armstrong(123))
print(is_armstrong(9474))