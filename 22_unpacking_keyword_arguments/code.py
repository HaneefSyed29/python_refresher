def named(**kwargs): # -> dictionary unpacking
  print(kwargs)

named(name="Bob", age=25)

def named2(name, age):
  print(name, age)

details = {'name': "Bob", 'age': 25}

named(**details) # -> converting it into kwargs

# function call inside a fucntion

def named(**kwargs):
  print(kwargs)

def print_nicely(**kwargs):
  named(**kwargs)
  for arg, value in kwargs.items():
    print(arg, value)

print_nicely(name="bob", age=25)

