numbers = [10,23,45,50]
odd_numbers = 0
even_numbers = 0

for num in numbers:
  if num % 2 == 0:
    even_numbers += 1
  else:
    odd_numbers += 1

print('Even numbers : ',even_numbers)
print('Odd numbers : ',odd_numbers)