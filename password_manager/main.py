from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def random_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(5, 7)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    letter_list = [random.choice(letters) for char in range(nr_letters)]
    symbols_list = [random.choice(symbols) for char in range(nr_symbols)]
    numbers_list = [random.choice(numbers) for char in range(nr_numbers)]

    password_list = letter_list + symbols_list + numbers_list
    random.shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
# def save():
#     website = website_entry.get()
#     email = email_entry.get()
#     password = password_entry.get()
#
#     if len(website) == 0 or len(password) == 0:
#         messagebox.showinfo(message="Please do not leave any fields empty!")
#
#     else:
#         is_ok = messagebox.askokcancel(message=f"Do you want to save Website: {website} \nEmail: {email}"
#                                                               f" \nPassword: {password}")
#         if is_ok:
#              with open("data.txt", "a") as data_text:
#                  data_text.write(f"{website} | {email} | {password} \n")
#                  website_entry.delete(0, END)
#                  password_entry.delete(0, END)


def save():
    website = website_entry.get().title()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "Email": email,
            "Password": password
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(message="Please do not leave any fields empty!")

    else:
        try:
            with open("data.json", "r") as data_text:
                data = json.load(data_text)
        except FileNotFoundError:
            with open("data.json", "w") as data_text:
                json.dump(new_data, data_text, indent=4)
        else:
            data.update(new_data)
            with open("data.json", "w") as data_text:
                json.dump(data, data_text, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)

def find_password():
    try:
        with open("data.json", "r") as data_text:
            search_data = json.load(data_text)
            search_website = website_entry.get().title()
    except FileNotFoundError:
        messagebox.showinfo(message="No data file found")
    else:
        if search_website in search_data:
            search_details = search_data[search_website]
            search_details_email = search_details["Email"]
            search_details_password = search_details["Password"]
            messagebox.showinfo(message=f"Email: {search_details_email}\n Password: {search_details_password}")
        else:
            messagebox.showinfo(message=f"No details for {search_website} exists")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)


canvas = Canvas(width=200, height=200)
lock_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=lock_img)
canvas.grid(row=0, column=1)

website_label = Label(text="Website:")
website_label.grid(column=0, row=1)


email_label = Label(text="Email/Username:")
email_label.grid(column=0, row=2)

password_label = Label(text="Password:")
password_label.grid(column=0, row=3)


website_entry = Entry(width=21)
website_entry.grid(column=1, row=1)
website_entry.focus()

email_entry = Spinbox(values=("yashita2907@gmail.com", "yashita2901@gmail.com", "yashitag29@gmail.com"), width=34)
email_entry.grid(column=1, row=2, columnspan=2)

# email_entry = Entry(width=35)
# email_entry.grid(column=1, row=2, columnspan=2)
# email_entry.insert(END, "yashita2907@gmail.com")

password_entry = Entry(width=21)
password_entry.grid(column=1, row=3)

generate_password_button = Button(text="Generate Password", command=random_password)
generate_password_button.grid(row=3, column=2)

add_button = Button(text="Add", width=36, command=save)
add_button.grid(row=4, column=1, columnspan=2)

search_button = Button(text="Search", width=14, command=find_password)
search_button.grid(row=1, column=2)



window.mainloop()

