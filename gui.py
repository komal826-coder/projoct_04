import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

from detect import detect_hair


window = tk.Tk()
window.title("Long Hair Identification System")
window.geometry("900x700")
window.configure(bg="white")


title = tk.Label(
    window,
    text="Long Hair Identification System",
    font=("Arial", 22, "bold"),
    bg="white"
)
title.pack(pady=15)


image_label = tk.Label(
    window,
    text="Image Preview",
    font=("Arial", 14),
    bg="white"
)
image_label.pack(pady=20)


result_label = tk.Label(
    window,
    text="Prediction will appear here",
    font=("Arial", 17),
    bg="white",
    fg="blue"
)
result_label.pack(pady=20)


selected_image = None


def upload_image():

    global selected_image

    file_path = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if not file_path:
        return

    try:
        image = Image.open(file_path)
        image.thumbnail((550, 400))

        photo = ImageTk.PhotoImage(image)

        image_label.config(
            image=photo,
            text=""
        )

        image_label.image = photo

        selected_image = file_path

        result_label.config(
            text="Image uploaded successfully.\nClick 'Detect Hair' to predict."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"Could not open image:\n{e}"
        )


def detect_image():

    if selected_image is None:

        messagebox.showwarning(
            "No Image",
            "Please upload an image first."
        )

        return

    try:

        result = detect_hair(selected_image)

        result_label.config(
            text=f"Hair Length : {result}"
        )

    except Exception as e:

        messagebox.showerror(
            "Detection Error",
            str(e)
        )


upload_btn = tk.Button(
    window,
    text="Upload Image",
    command=upload_image,
    font=("Arial", 14),
    width=20
)
upload_btn.pack(pady=10)


detect_btn = tk.Button(
    window,
    text="Detect Hair",
    command=detect_image,
    font=("Arial", 14),
    width=20
)
detect_btn.pack(pady=10)


exit_btn = tk.Button(
    window,
    text="Exit",
    command=window.destroy,
    font=("Arial", 14),
    width=20
)
exit_btn.pack(pady=10)


def run_gui():
    window.mainloop()