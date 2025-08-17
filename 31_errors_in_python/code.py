def divide(dividend, divisor):
  if divisor == 0:
    raise ZeroDivisionError("Divisor cannot be zero.")
  return dividend/divisor

# divide(15, 0)

grades = [78, 99, 85, 100]
# grades = []

print("Welcome to average grade program.")
try:
  average = divide(sum(grades), len(grades))
except ZeroDivisionError as e:
  print(e)
  print("There are no grades yet in your list.")
else:
  print(f"The average grade is {average}")
finally:
  print("Thank you!")
