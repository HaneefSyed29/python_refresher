add = lambda x, y: x + y
print((lambda a, b: a + b)(10, 5))
print(add(5, 10))

# importance of map
def double(x):
  return x * 2

sequence = [1, 2, 3, 4]
doubled = [x * 2 for x in sequence]
doubled = [double(x) for x in sequence]
doubled = [(lambda x:x*2)(x) for x in sequence]
doubled = list(map(double, sequence)) # -> this keyword is important

# map will return a map object and not a list so we need to wrap it sometimes
