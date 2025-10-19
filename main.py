import tkinter as tk
from tkinter import messagebox
import csv
import os

FEEDBACK_FILE = "feedback_tkinter.csv"

def save_feedback(name, email, rating, comments):
    file_exists = os.path.isfile(FEEDBACK_FILE)
    with open(FEEDBACK_FILE, 'a', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['Name', 'Email', 'Rating', 'Comments'])
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "Name": name,
            "Email": email,
            "Rating": rating,
            "Comments": comments
        })

def submit_feedback():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    rating = rating_var.get()
    comments = comments_text.get("1.0", tk.END).strip()

    if not name or not email:
        messagebox.showerror("Error", "Please fill in both Name and Email.")
        return

    save_feedback(name, email, rating, comments)
    messagebox.showinfo("Thank You", "Your feedback has been submitted!")

    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    comments_text.delete("1.0", tk.END)
    rating_var.set(3)

root = tk.Tk()
root.title("Feedback Form")
root.geometry("400x400")

tk.Label(root, text="Name:").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Email:").pack()
email_entry = tk.Entry(root, width=40)
email_entry.pack()

tk.Label(root, text="Rating (1-5):").pack()
rating_var = tk.IntVar(value=3)
rating_menu = tk.OptionMenu(root, rating_var, 1, 2, 3, 4, 5)
rating_menu.pack()

tk.Label(root, text="Comments:").pack()
comments_text = tk.Text(root, height=5, width=40)
comments_text.pack()

submit_button = tk.Button(root, text="Submit Feedback", command=submit_feedback)
submit_button.pack(pady=10)

root.mainloop()
