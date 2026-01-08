import tkinter
import secrets
import string

def generate_password():
    length = int(length_entry.get())
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(chars) for _ in range(length))
    output_var.set(password)
    status_var.set("")
    copy_btn.config(state="normal")

def copy_to_clipboard():
    password = output_var.get()
    root.clipboard_clear()
    root.clipboard_append(password)
    status_var.set("Copied!")

def only_numbers(char):
    return char.isdigit()

root = tkinter.Tk()
root.title("Password Generator")
root.geometry("400x200")
root.resizable(False, False)

tkinter.Label(root, text="Set a Password Length:").pack(pady=5)

valid = root.register(only_numbers)

length_entry = tkinter.Entry(
    root,
    validate="key",
    validatecommand=(valid, "%S")
)

length_entry.insert(0, "10")
length_entry.pack(pady=5)

generate_btn = tkinter.Button(root, text="Generate Password", command=generate_password)
generate_btn.pack(pady=10)

output_var = tkinter.StringVar()
output_label = tkinter.Label(root, textvariable=output_var, width=50)
output_label.pack(pady=5)

copy_btn = tkinter.Button(root, state="disabled", text="Copy to Clipboard", command=copy_to_clipboard)
copy_btn.pack(pady=5)

status_var = tkinter.StringVar()
status_label = tkinter.Label(root, textvariable=status_var, fg="green")
status_label.pack(pady=5)

root.mainloop()