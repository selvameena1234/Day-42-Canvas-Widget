import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("400x250")

def convert_temp():
    try:
        temp = float(temp_spin.get())
        conversion = convert_combo.get()

        if conversion == "Celsius to Fahrenheit":
            result = (temp * 9/5) + 32
            result_label.config(text=f"Result: {result:.2f} °F")

        elif conversion == "Fahrenheit to Celsius":
            result = (temp - 32) * 5/9
            result_label.config(text=f"Result: {result:.2f} °C")

        else:
            messagebox.showwarning("Selection Error", "Please select conversion type.")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid numeric temperature.")

def reset_all():
    temp_spin.set(0)
    convert_combo.set("")
    result_label.config(text="")

tk.Label(root, text="Temperature Converter", font=("Arial", 14)).pack(pady=10)


tk.Label(root, text="Conversion Type").pack()
convert_combo = ttk.Combobox(
    root,
    values=["Celsius to Fahrenheit", "Fahrenheit to Celsius"],
    state="readonly",
    width=25
)
convert_combo.pack(pady=5)

tk.Label(root, text="Temperature Value").pack()
temp_spin = ttk.Spinbox(
    root,
    from_=-1000,
    to=1000,
    increment=1,
    width=10
)
temp_spin.set(0)
temp_spin.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Convert", command=convert_temp).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Reset", command=reset_all).grid(row=0, column=1, padx=10)

result_label = tk.Label(root, text="", font=("Arial", 12), fg="green")
result_label.pack(pady=10)

root.mainloop()
