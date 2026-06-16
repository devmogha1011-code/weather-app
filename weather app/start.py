print("Weather App Started")
import requests
response =requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)

print(response.json())
import requests

API_KEY = "8e783121feadbb6a47e5c1b8e0bfc731"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

data = response.json()

print(data)

temp = data["main"]["temp"]
humidity = data["main"]["humidity"]
condition = data["weather"][0]["description"]

print(temp, humidity, condition)

import tkinter as tk
import requests
API_KEY = "API KEY"

def get_weather():
    city = entry.get()

    if city == "":
        result_label.config(text="Enter a city name")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200:
            result_label.config(text="City not found ❌")
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        result_label.config(
            text=f"🌍 {city}\n\n🌡 {temp}°C\n💧 {humidity}%\n☁ {condition}"
        )

    except:
        result_label.config(text="Error fetching data")

 #UI 

root = tk.Tk()
root.title("Weather App")
root.geometry("350x400")
root.configure(bg="#0f172a")  
# Title
title = tk.Label(
    root,
    text="Weather App",
    font=("Helvetica", 18, "bold"),
    bg="#0f172a",
    fg="white"
)
title.pack(pady=20)

# Input box
entry = tk.Entry(
    root,
    font=("Helvetica", 14),
    width=20,
    justify="center"
)
entry.pack(pady=10)

# Button
button = tk.Button(
    root,
    text="Get Weather",
    command=get_weather,
    font=("Helvetica", 12, "bold"),
    bg="#A2000B",
    fg="white",
    activebackground="#1d4ed8",
    padx=10,
    pady=5
)
button.pack(pady=10)

# Result card (like a box)
frame = tk.Frame(root, bg="#1e293b", padx=20, pady=20)
frame.pack(pady=20)

result_label = tk.Label(
    frame,
    text="Enter city to get weather",
    font=("Helvetica", 12),
    bg="#1e293b",
    fg="white",
    justify="center"
)
result_label.pack()

root.mainloop()