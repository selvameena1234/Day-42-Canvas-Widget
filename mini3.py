import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Shape Animation on Canvas")
root.geometry("500x400")

canvas = tk.Canvas(root, width=400, height=200, bg="white")
canvas.pack(pady=10)

shape_id = None
x_pos = 10
y_pos = 100
running = False

def draw_shape():
    global shape_id, x_pos
    canvas.delete("all")
    x_pos = 10

    shape = shape_combo.get()

    if shape == "Circle":
        shape_id = canvas.create_oval(x_pos, 80, x_pos+40, 120, fill="skyblue")
    elif shape == "Square":
        shape_id = canvas.create_rectangle(x_pos, 80, x_pos+40, 120, fill="green")
    elif shape == "Rectangle":
        shape_id = canvas.create_rectangle(x_pos, 90, x_pos+60, 120, fill="orange")

def animate():
    global x_pos, running

    if not running:
        return

    try:
        speed = int(speed_spin.get())
        if speed <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Speed", "Please enter a valid positive number.")
        running = False
        return

    canvas.move(shape_id, speed, 0)
    x_pos += speed

    if x_pos < 400:
        root.after(50, animate)

def start_animation():
    global running
    if not shape_combo.get():
        messagebox.showwarning("Select Shape", "Please select a shape.")
        return
    running = True
    draw_shape()
    animate()

def pause_animation():
    global running
    running = False

def reset_animation():
    global running
    running = False
    canvas.delete("all")

control_frame = tk.Frame(root)
control_frame.pack(pady=10)


tk.Label(control_frame, text="Select Shape").grid(row=0, column=0, padx=5)
shape_combo = ttk.Combobox(
    control_frame,
    values=["Circle", "Square", "Rectangle"],
    state="readonly",
    width=12
)
shape_combo.grid(row=0, column=1, padx=5)
tk.Label(control_frame, text="Speed").grid(row=0, column=2, padx=5)
speed_spin = ttk.Spinbox(
    control_frame,
    from_=1,
    to=20,
    increment=1,
    width=5
)
speed_spin.set(5)
speed_spin.grid(row=0, column=3, padx=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Start", command=start_animation).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Pause", command=pause_animation).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="Reset", command=reset_animation).grid(row=0, column=2, padx=10)

root.mainloop()
