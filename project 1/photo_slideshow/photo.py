from itertools import cycle
from PIL import Image, ImageTk
import time
import tkinter as tk

root=tk.Tk()
root.title("Image Slideshow Viewer")

#List of Image Path 
image_paths = [
    r"C:\users\a\Pictures\Camera Roll\WIN_20260714_08_13_37_Pro.jpg",
    r"C:\users\a\Pictures\Nearby Share\20240107_160630.jpg",
    r"C:\users\a\Pictures\Nearby Share\IMG_20231225_173155.jpg",
    r"C:\users\a\Pictures\Nearby Share\IMG_20231225_114511_136.webp"
]

#resize the images to 1080x1080
image_size =(630,630)
images=[Image.open(path). resize(image_size) for path in image_paths]
photo_images=[ImageTk.PhotoImage(image) for image in images]

lable = tk.Label(root)
lable.pack()

def update_image():
    for photo_image in photo_images:
        lable.config(image=photo_image)
        lable.update()
        time.sleep(3)

slidshow = cycle(photo_images)

def start_slideshow():
    for _ in range(len(image_paths)):
        update_image()

play_button = tk.Button(root, text='Play Slideshow', command=start_slideshow)
play_button.pack()

root.mainloop()