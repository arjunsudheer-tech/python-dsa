numbers = [10,20,10,30,10,40,20,10]
target = 10
count = 0

for num in numbers:
  if num == target:
    count += 1

print(target,'appears',count,'times')