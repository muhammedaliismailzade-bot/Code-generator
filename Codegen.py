import secrets
import customtkinter as tk
import string
tk.set_appearance_mode("system")
tk.set_default_color_theme("green")
app = tk.CTk()
app.geometry("300x400")
app.title("Generator")
def generate_password():
    length = int(slider.get())
    chars= string.ascii_letters + string.digits +string.punctuation
    password = "".join(secrets.choice(chars) for _ in range(length))
    entry.delete(0, "end")
    entry.insert(0,password)

def symbn(x):
    Number.configure(text=f"Symbols: {int(x)}")
def copy_password():
    app.clipboard_clear()
    app.clipboard_append(entry.get())


Number = tk.CTkLabel(app, text="Symbols: 19")
entry= tk.CTkEntry(app, width=250)
slider = tk.CTkSlider(app, from_=6, to=32, command=symbn)
entry.pack(pady=15)
btn = tk.CTkButton(app, text="Create", command = generate_password)
btn_copy = tk.CTkButton(app, text="Copy", command = copy_password)
Number.pack(pady=(10,0))
slider.pack(pady=15)
btn.pack(pady=15)
btn_copy.pack(pady=10)
app.mainloop()
