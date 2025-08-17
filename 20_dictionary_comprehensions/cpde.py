users = [
  (0, "Bob", "pass1"),
  (1, "Adam", "pass2"),
  (2, "Amen", "pass3"),
  (3, "John", "pass4"),
]

# user_info comprehension

username_mapping = {user[1]: user for user in users}

username_input = input("Enter your username:")
password_input = input("Enter your password:")

_, username, password = username_mapping[username_input]

if password_input == password:
  print("correct password")
else:
  print("Wrong password")

print(username_mapping)