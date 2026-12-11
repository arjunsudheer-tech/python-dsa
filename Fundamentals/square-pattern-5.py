n = 4

for i in range(1,n+1):
  for j in range(1,n+1):
    print(chr(ord('A') + (i+j)-2),end=' ')
  print()