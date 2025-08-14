from tkinter import *
from tkinter import messagebox
from random import randint,choice,shuffle
# from typing import final

import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_pass():
    letters = [
        'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o',
        'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D',
        'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S',
        'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
    ]
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    #easy generator where characters are arranged in sequence
    password_letters=[choice(letters) for _ in range(randint(6,9))]
    password_symbols=[choice(symbols) for _ in range(randint(2,4))]
    password_numbers=[choice(numbers) for _ in range(randint(2,4))]
    password_list = password_letters + password_numbers + password_symbols

    shuffle(password_list)
    password = "".join(password_list)

    password_entry.insert(0,password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():

    website=website_entry.get()
    email=email_entry.get()
    password=password_entry.get()
    new_data={
        website:{
            "email":email,
            "password":password
        }}

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title='There is a problem.',
                            message='Please make sure you have entered all the details.')

    else:
        is_ok=messagebox.askokcancel(title=website,message=f'These are the details you entered:'
                                                     f'\nWebsite: {website}\nPassword: {password}')

        if is_ok:
            try:
                with open('password.json',mode='r') as file:
                    #read old data
                    data=json.load(file)
            except FileNotFoundError:
                with open('password.json',mode='w') as file:
                    json.dump(new_data, file, indent=4)
            else:
                #update the data
                data.update(new_data)
                with open('password.json',mode='w') as file:
                    #rewrite the new data into the json
                    json.dump(data,file, indent=4)
            finally:
                website_entry.delete(0,END)
                password_entry.delete(0,END)
# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title('Password Manager')
window.config(padx=50,pady=50)

canvas=Canvas(width=200,height=200)
lock_image=PhotoImage(file='logo.png')
canvas.create_image(100,95,image=lock_image)
canvas.grid(column=1,row=0)

website_label=Label(text='Website:')
website_label.grid(column=0,row=1)

website_entry=Entry(width=51)
website_entry.grid(column=1 ,row=1, columnspan=2)
website_entry.focus()

email_label=Label(text='Email/Username:')
email_label.grid(column=0,row=2)

email_entry=Entry(width=51)
email_entry.grid(column=1 ,row=2,columnspan=2)
email_entry.insert(0,'imraghav@amail.com')

password_label=Label(text='Password:')
password_label.grid(column=0,row=3)

password_entry=Entry(width=33)
password_entry.grid(column=1,row=3)

generate_password_button=Button(text='Generate Password', command=generate_pass)
generate_password_button.grid(column=2,row=3)

add_button=Button(text="Add",width=44, command=save_password)
add_button.grid(row=4,column=1,columnspan=2)
window.mainloop()