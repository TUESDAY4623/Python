import random
import pymongo
import tkinter as tk
from PIL import Image, ImageTk

window = tk.Tk()
# Load and convert image
img = Image.open("expansion_.jpg")
photo = ImageTk.PhotoImage(img)
window.geometry(f"{img.width}x{img.height}")
label = tk.Label(window, image=photo)

label = tk.Label(window,
                 activebackground="black",
                 background="gray",
                 anchor="center",
                 height="100",
                 width="100",
                 image= photo,
                 text="Hello, Tkinter!")
label.pack()
window.mainloop()