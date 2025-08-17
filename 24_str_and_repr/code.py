class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  # def __str__(self):
  #   return f"Person {self.name}, {self.age} years old."
  
  def __repr__(self):
    return f"<Person('{self.name}', {self.age})>"
  
  # if str and repr method both are there then the str menthod will work
  
p1 = Person("Haneef", 23)
print(p1)