from tkinter import *
import bcrypt


def validate(password):
    hash = b'$2b$12$LuA36xJpk3npnrNTfTLybeqoc5XCL1vYbnfRUiJTXqGCsnmc6xpRu'
    password = bytes(password,'utf-8')
    if bcrypt.checkpw(password=password, hashed_password=hash):
        print("Login successful")
    else:
        print("Invalid password")

root = Tk()

pass_label = Label(root, text="Enter Password")
pass_label.pack()
pass_entry = Entry(root)
pass_entry.pack()
validate_button = Button(root, text="Validate", command=lambda : validate(pass_entry.get()))
validate_button.pack()

root.geometry("300x300")
root.mainloop()