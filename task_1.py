from tkinter import *
from tkinter import ttk
import requests

def get_weather():
    city = city_entry.get()
    api_key = "fc7fda8066ad1c9db10410d2a950f580"

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ru"

    try:
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            temp_label.config(text="Город не найден")
            return

        temp = data['main']['temp']
        icon_code = data['weather'][0]['icon']

        temp_label.config(text=f"{round(temp)}°C")

        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_data = requests.get(icon_url).content

        img = PhotoImage(data=icon_data)
        icon_label.config(image=img)
        icon_label.image = img

    except Exception as e:
        temp_label.config(text="Ошибка сети")
        print(f"Ошибка: {e}")

root = Tk()
root.title("Weather")
root.geometry("300x350")

style = ttk.Style()
style.configure("TButton", padding=5)

city_entry = ttk.Entry(root, font=("Arial", 14), justify="center")
city_entry.pack(pady=20)
city_entry.insert(0, "Москва")

btn = ttk.Button(root, text="Показать погоду", command=get_weather)
btn.pack()

temp_label = Label(root, text="", font=("Arial", 30, "bold"))
temp_label.pack(pady=20)

icon_label = Label(root)
icon_label.pack()

root.mainloop()