def divide(dividend, divisor):
  if divisor == 0:
    raise ZeroDivisionError("Divisor cannot be zero.")
  return dividend / divisor

def calculate(*values, operator):
  return operator(*values)

print(calculate(10, 2, operator=divide))