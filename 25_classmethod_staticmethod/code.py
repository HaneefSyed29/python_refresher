class ClassTest:
  def instance_method(self):
    print(f"Called instance_method of {self}")

  @classmethod
  def class_method(cls):
    print(f"Called class_method of {cls}")

  @staticmethod
  def static_method():
    print(f"Called static_method")

test = ClassTest()
test.instance_method()
test.class_method()
ClassTest.class_method()
test.static_method()

class Book:
  TYPES = ("hardcover", "papercover")

  def __init__(self, name, book_type, weight):
    self.name = name
    self.book_type = book_type
    self.weight = weight

  def __repr__(self):
    return f"<Book {self.name}, {self.book_type}, weighting {self.weight}g>"
  
  @classmethod
  def hardcover(cls, name, page_weight):
    return cls(name, cls.TYPES[0], page_weight + 100)
  
  @classmethod
  def papercover(cls, name, page_weight):
    return cls(name, cls.TYPES[1], page_weight)


book = Book.hardcover("Harry Potter", 1500)
light = Book.papercover("Harry Potter", 1500)
print(book)
print(light)