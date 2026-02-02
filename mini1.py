from tkinter import Tk, Canvas, Button, ttk 
def draw_rectangle(): 
    canvas.create_rectangle(50, 50, 200, 200, fill="blue") 
def draw_circle(): 
    canvas.create_oval(250, 50, 400, 200, fill="red") 
def clear_canvas(): 
    canvas.delete("all") 
def change_color(event): 
    global color 
    color = event.widget.get()  
root = Tk() 
root.title("Drawing Application") 
canvas = Canvas(root, width=500, height=500, bg="white") 
canvas.pack() 

Button(root, text="Draw Rectangle", command=draw_rectangle).pack(side="left") 
Button(root, text="Draw Circle", command=draw_circle).pack(side="left") 
Button(root, text="Clear", command=clear_canvas).pack(side="left") 
color_combobox = ttk.Combobox(root, values=["blue", "red", "green", "yellow"]) 
color_combobox.pack(side="left") 
color_combobox.bind("<<ComboboxSelected>>", change_color) 
root.mainloop()