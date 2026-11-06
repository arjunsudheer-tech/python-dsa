numbers = [10,20,30,40,50]
reversed = []

for i in range(len(numbers)-1,-1,-1):
  reversed.append(numbers[i])

print(reversed)