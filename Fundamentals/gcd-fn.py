def gcd(a,b):
  while b != 0:
    rem = a % b
    a = b
    b = rem

  return a

print(gcd(12,18))
print(gcd(20,30))
print(gcd(7,13))