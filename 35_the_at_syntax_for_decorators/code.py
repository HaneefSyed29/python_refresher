import functools

user = {"username": "jose", "access_level": "admin"}

def make_secure(access_level):
  def decorator(func):
    @functools.wraps(func)
    def secure_fucntion(*args, **kwargs):
      if user["access_level"] == access_level:
        return func(*args, **kwargs)
      else:
        return f"No {access_level} permissions for {user['username']}."
    
    return secure_fucntion
  return decorator

@make_secure("admin") # -> if we use this decorator then we dont need to call the make_secure function as sucn rather it is by default will go to the make_secure itself
# here the problem is we will loose the doc for the get_admin_password and we will reassign the pass for the make_secure fucntion
def get_admin_password(): # -> if we want to pass any arguments to the function here it is
  return f"@1234"

@make_secure("user")
def get_dashboard_password():
  return "user : user password"

print(get_admin_password())
print(get_dashboard_password())
print(get_admin_password.__name__)
   
