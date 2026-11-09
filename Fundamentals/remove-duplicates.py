numbers = [5,5,10,10,15,5,20]
new_list = []

for num in numbers:
  if num not in new_list:
    new_list.append(num)

print(new_list)