number = 7
user_input = input("Would you like to play? (Y/n)")

while user_input != "n":
  user_number = int(input("Guess our number:"))
  if user_number == number:
    print("You guessed correctly!")
  elif number - user_number in (1, -1):
    print("You were off by one.")
  else:
    print("Sorry, it's wrong!")

  user_input = input("Would you like to play? (Y/n)")

friends = ["Rolf", "Jen", "Bob", "Anne"]

for friend in friends:
  print(friend)

grades = [35, 67, 98, 100, 100]
total = 0
amount = len(grades)

for grade in grades:
  total += grade

average = total / amount
print(average)