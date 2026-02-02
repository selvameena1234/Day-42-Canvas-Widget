import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Day 42 - Canvas & Widgets")
root.geometry("900x600")
canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.place(x=20, y=20)
rect = canvas.create_rectangle(50, 50, 150, 120, fill="skyblue")
oval = canvas.create_oval(180, 50, 260, 120, fill="pink")
line = canvas.create_line(50, 150, 260, 150, width=3)
try:
    img = Image.open("image.png")
    img = img.resize((80, 80))
    photo = ImageTk.PhotoImage(img)
    img_item = canvas.create_image(330, 80, image=photo)
except:
    pass

dx = 2
def animate():
    canvas.move(rect, dx, 0)
    root.after(50, animate)
animate()

def draw_circle(event):
    canvas.create_oval(event.x-10, event.y-10, event.x+10, event.y+10, fill="red")

canvas.bind("<Button-1>", draw_circle)

last_x, last_y = None, None
def draw_motion(event):
    global last_x, last_y
    if last_x:
        canvas.create_line(last_x, last_y, event.x, event.y)
    last_x, last_y = event.x, event.y

canvas.bind("<Motion>", draw_motion)
tk.Label(root, text="Fruits List").place(x=460, y=20)

listbox = tk.Listbox(root, selectmode=tk.MULTIPLE, height=6)
listbox.place(x=460, y=50)

fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]
for fruit in fruits:
    listbox.insert(tk.END, fruit)

scroll = tk.Scrollbar(root)
scroll.place(x=600, y=50, height=120)

listbox.config(yscrollcommand=scroll.set)
scroll.config(command=listbox.yview)

entry_item = tk.Entry(root)
entry_item.place(x=460, y=180)

def add_item():
    listbox.insert(tk.END, entry_item.get())

def remove_item():
    for i in reversed(listbox.curselection()):
        listbox.delete(i)

tk.Button(root, text="Add", command=add_item).place(x=460, y=210)
tk.Button(root, text="Remove", command=remove_item).place(x=510, y=210)

def show_selected(event):
    selected = listbox.curselection()
    if selected:
        value = listbox.get(selected[0])
        selected_label.config(text=f"Selected: {value}")

listbox.bind("<<ListboxSelect>>", show_selected)

selected_label = tk.Label(root, text="")
selected_label.place(x=460, y=250)
text_box = tk.Text(root, height=6, width=35)
text_box.place(x=460, y=280)

scroll2 = tk.Scrollbar(root)
scroll2.place(x=760, y=280, height=120)

text_box.config(yscrollcommand=scroll2.set)
scroll2.config(command=text_box.yview)
tk.Label(root, text="Select Country").place(x=20, y=350)
country_cb = ttk.Combobox(root, values=["India", "USA"], state="readonly")
country_cb.place(x=140, y=350)

tk.Label(root, text="Select City").place(x=20, y=380)
city_cb = ttk.Combobox(root, state="readonly")
city_cb.place(x=140, y=380)

def update_city(event):
    if country_cb.get() == "India":
        city_cb["values"] = ["Chennai", "Bangalore", "Delhi"]
    else:
        city_cb["values"] = ["New York", "Texas", "California"]

country_cb.bind("<<ComboboxSelected>>", update_city)

def show_city(event):
    city_label.config(text=f"City: {city_cb.get()}")

city_cb.bind("<<ComboboxSelected>>", show_city)
city_label = tk.Label(root, text="")
city_label.place(x=140, y=410)
tk.Label(root, text="Select Quantity").place(x=20, y=450)

spin = tk.Spinbox(root, from_=1, to=10, increment=1)
spin.place(x=140, y=450)
