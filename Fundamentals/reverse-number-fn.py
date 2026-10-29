def reverse_number(num):
  rev = 0
  num = abs(num)

  while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10

  return rev

print(reverse_number(1234))
print(reverse_number(567))
print(reverse_number(900))
print(reverse_number(0))