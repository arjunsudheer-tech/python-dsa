numbers = [1,2,3,4,5]
k = 2
rotated = []
length = len(numbers)

for i in range(length-k , length):
  rotated.append(numbers[i])

for i in range(length-k):
  rotated.append(numbers[i])

print(rotated)