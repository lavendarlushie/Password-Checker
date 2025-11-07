from tkinter import *

def check_strength():
    password = entry.get()
    length = len(password)

    if length == 0:
        result_label.config(text="Please enter a password", fg="red")
    elif length < 5:
        result_label.config(text="Password Strength: Weak", fg="red")
    elif 5 <= length < 8:
        result_label.config(text="Password Strength: Moderate", fg="orange")
    else:
        result_label.config(text="Password Strength: Strong", fg="green")

root = Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.config(bg="#e6f2ff")

title_label = Label(root, text="Password Strength Checker", font=("Arial", 14, "bold"), bg="#e6f2ff")
title_label.pack(pady=15)

label = Label(root, text="Enter your password:", font=("Arial", 12), bg="#e6f2ff")
label.pack(pady=5)

entry = Entry(root, show="*", font=("Arial", 12), width=25, bd=2, relief="solid")
entry.pack(pady=5)

button = Button(root, text="Check Strength", command=check_strength, font=("Arial", 11, "bold"), bg="#007acc", fg="white", width=15)
button.pack(pady=10)

result_label = Label(root, text="", font=("Arial", 12, "bold"), bg="#e6f2ff")
result_label.pack(pady=10)

root.mainloop()
