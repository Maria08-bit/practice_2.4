import os
import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO


os.environ['TCL_LIBRARY'] = r'C:\Users\Mari\AppData\Local\Programs\Python\Python313\tcl\tcl8.6'
os.environ['TK_LIBRARY'] = r'C:\Users\Mari\AppData\Local\Programs\Python\Python313\tcl\tk8.6'


def show_cat():
    try:
        result_label.config(text="Загрузка кота...")
        url = "https://api.thecatapi.com/v1/images/search"
        data = requests.get(url, timeout=5).json()
        image_url = data[0]["url"]
        show_image(image_url)
    except Exception as e:
        result_label.config(text=f"Ошибка: {e}")


def show_dog():
    try:
        result_label.config(text="Загрузка собаки...")
        url = "https://dog.ceo/api/breeds/image/random"
        data = requests.get(url, timeout=5).json()
        image_url = data["message"]
        show_image(image_url)
    except Exception as e:
        result_label.config(text=f"Ошибка: {e}")

def show_image(url):
    try:
        response = requests.get(url, timeout=5)
        img_data = Image.open(BytesIO(response.content))
        img_data = img_data.resize((300, 300))
        img = ImageTk.PhotoImage(img_data)

        image_label.config(image=img)
        image_label.image = img
        result_label.config(text="")
    except Exception as e:
        result_label.config(text=f"Ошибка загрузки: {e}")

root = tk.Tk()
root.title("Коты и Собаки")
root.geometry("400x450")

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text=" Получить кота", command=show_cat,
          bg="orange", fg="white", width=15).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text=" Получить собаку", command=show_dog,
          bg="brown", fg="white", width=15).pack(side=tk.LEFT, padx=5)

result_label = tk.Label(root, text="Нажмите кнопку", fg="gray")
result_label.pack(pady=5)

image_label = tk.Label(root, bg="lightgray")
image_label.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

root.mainloop()