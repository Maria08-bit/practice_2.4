import os
import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO
import threading

os.environ['TCL_LIBRARY'] = r'C:\Users\Mari\AppData\Local\Programs\Python\Python313\tcl\tcl8.6'
os.environ['TK_LIBRARY'] = r'C:\Users\Mari\AppData\Local\Programs\Python\Python313\tcl\tk8.6'

API_KEY = "2d85e0da5cdee313e33344afc12a0823"


def fetch_weather():

    city = entry.get()

    if not city:
        result_label.config(text="Введите город!")
        return

    result_label.config(text="Загрузка...")
    icon_label.config(image='')
    root.update()

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url, timeout=10)
        data = response.json()

        if response.status_code != 200:
            result_label.config(text="Город не найден!")
            return

        temp = data["main"]["temp"]
        icon_code = data["weather"][0]["icon"]

        result_label.config(text=f"Температура: {temp}°C")

        icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url, timeout=10)
        img_data = Image.open(BytesIO(icon_response.content))
        img = ImageTk.PhotoImage(img_data)

        icon_label.config(image=img)
        icon_label.image = img

    except requests.exceptions.ConnectionError:
        result_label.config(text="Ошибка: нет подключения к интернету!")
    except requests.exceptions.Timeout:
        result_label.config(text="Ошибка: превышено время ожидания!")
    except Exception as e:
        result_label.config(text=f"Ошибка: {str(e)}")

def get_weather():

    thread = threading.Thread(target=fetch_weather)
    thread.daemon = True
    thread.start()

root = tk.Tk()
root.title("Погода")
root.geometry("300x400")
root.resizable(False, False)

tk.Label(root, text="Введите город:", font=("Arial", 10)).pack(pady=5)
entry = tk.Entry(root, font=("Arial", 12), justify='center')
entry.pack(pady=5, padx=20, fill=tk.X)

btn = tk.Button(
    root,
    text="Узнать погоду",
    command=get_weather,
    font=("Arial", 10),
    bg="#4CAF50",
    fg="white",
    activebackground="#45a049",
    cursor="hand2"
)
btn.pack(pady=10)

result_frame = tk.Frame(root, relief=tk.SUNKEN, bd=1)
result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

result_label = tk.Label(
    result_frame,
    text="Введите город и нажмите кнопку",
    font=("Arial", 11),
    wraplength=250
)
result_label.pack(pady=10)

icon_label = tk.Label(result_frame)
icon_label.pack(pady=10)

entry.bind('<Return>', lambda event: get_weather())

root.mainloop()