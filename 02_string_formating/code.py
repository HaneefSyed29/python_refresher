name = "Bob"
greeting = f"Hello, {name}"

print(greeting)

name = "Rolf"

print(greeting)

# templates

name = "Haneef"
greeting = "hello {}, today is {}".format("Haneef", "Monday")

print(greeting)

longer_templates = "Hello {}, today is {}"
print(longer_templates.format("Haneef", "Monday"))