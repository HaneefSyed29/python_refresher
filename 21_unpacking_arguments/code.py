def multiple(*args): # -> args will contain the tuple of all the arguments
  print(args)
  total = 1
  for arg in args:
    total *= arg
  return total

print(multiple(1, 2, 3, 4))

def add(x, y):
  return x + y

nums = [3, 5]
print(add(*nums))
nums = {"x": 4, "y": 4}
print(add(**nums))