import tkinter as tk
from tkinter import ttk
import requests
from PIL import Image, ImageTk
import io

root = tk.Tk()
root.title("Котики и собачки")
root.geometry("800x800")
root.configure(bg="#f0f4f8")

style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 13), padding=10)
style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), background="#f0f4f8")

ttk.Label(root, text="Фото кота или собаки", style="Header.TLabel").pack(pady=(20, 15))

center_frame = ttk.Frame(root)
center_frame.pack(pady=10, padx=10, fill="both", expand=True)

center_frame.columnconfigure(0, weight=1)
center_frame.rowconfigure(0, weight=1)

image_label = ttk.Label(center_frame, background="#f0f4f8")
image_label.grid(row=0, column=0)

status_var = tk.StringVar(value="Нажми кнопку")
status_label = ttk.Label(root, textvariable=status_var, font=("Segoe UI", 11), background="#f0f4f8")
status_label.pack(pady=(0, 15))

current_image = None


def clear_image():
    global current_image
    image_label.configure(image="")
    current_image = None


def show_image_from_url(url):
    global current_image
    try:
        status_var.set("Загружаю...")
        root.update()

        r = requests.get(url, timeout=8)
        r.raise_for_status()

        img_data = r.content
        img = Image.open(io.BytesIO(img_data))

        max_size = (680, 680)
        img.thumbnail(max_size, Image.Resampling.LANCZOS)

        current_image = ImageTk.PhotoImage(img)
        image_label.configure(image=current_image)
        status_var.set("Готово")

    except Exception as e:
        status_var.set(f"Ошибка: {str(e)}")
        clear_image()


def get_random_cat():
    try:
        r = requests.get("https://api.thecatapi.com/v1/images/search", timeout=6)
        data = r.json()
        url = data[0]["url"]
        show_image_from_url(url)
    except:
        status_var.set("ошибка")
        clear_image()


def get_random_dog():
    try:
        r = requests.get("https://dog.ceo/api/breeds/image/random", timeout=6)
        data = r.json()
        url = data["message"]
        show_image_from_url(url)
    except:
        status_var.set("ошибка")
        clear_image()


btn_frame = ttk.Frame(root)
btn_frame.pack(pady=20)

ttk.Button(btn_frame, text="Получить фото кота", command=get_random_cat, width=18).pack(side="left", padx=30)
ttk.Button(btn_frame, text="Получить фото собаки", command=get_random_dog, width=18).pack(side="left", padx=30)

root.mainloop()