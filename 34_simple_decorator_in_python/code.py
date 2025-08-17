user = {"username": "jose", "access_level": "admin"}

def get_admin_password():
  return "1234"

# -> the below function is just a waste of code :(
# def secure_get_admin():
#   if user["access_level"] == "admin":
#     return get_admin_password()

def make_secure(func):
  def secure_fucntion():
    if user["access_level"] == "admin":
      return func()
    else:
      return f"No admin permissions for {user['username']}."
  
  return secure_fucntion

get_admin_password = make_secure(get_admin_password)
print(get_admin_password())
   
