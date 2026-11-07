numbers = [10,50,30,80,60]

largest = numbers[0]
second_largest = None

for num in numbers:
  if num > largest:
    second_largest = largest 
    largest = num
  elif num < largest and (second_largest is None or num > second_largest):
    second_largest = num

print(second_largest)