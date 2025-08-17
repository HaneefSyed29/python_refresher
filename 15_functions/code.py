def hello():
  print("Hello World")

hello()

def user_age_in_seconds():
  user_age = int(input("Enter your age:"))
  age_seconds = user_age * 365 * 24 * 60 * 60
  print(f"Your age in seconds is {age_seconds}")

user_age_in_seconds()

# the below code will be a bit confusing but it's interesting
def add_friend():
  friends.append("Sufiyan")

friends = [] # -> this will be used only after the line 18 when the functions call
add_friend()
print(friends)