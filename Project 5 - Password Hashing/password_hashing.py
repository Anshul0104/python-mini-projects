import bcrypt

password = b"thisismypassword"
hashed = bcrypt.hashpw(password=password,salt=bcrypt.gensalt())
print(hashed)


enter_pass = input("Enter password")
enter_pass = bytes(enter_pass,'utf-8')
if bcrypt.checkpw(enter_pass, hashed_password=hashed):
    print("Login successful")
else:
    print("Invalid password")