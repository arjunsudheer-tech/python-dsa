def largest(a,b,c):
  if a >= b and a >= c:
    return a
  elif b >= a and b >= c:
    return b
  else:
    return c

print(largest(10,25,15))
print(largest(-2,-1,-15))