import datetime
import tkinter as tk
from tkinter import ttk

import matplotlib.pyplot as plt
import pytz
import swisseph as swe
from geopy.geocoders import Nominatim

# знаки зодиака
SIGNS = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]

PLANETS = {
    "Sun": swe.SUN,
    "Moon": swe.MOON,
    "Mercury": swe.MERCURY,
    "Venus": swe.VENUS,
    "Mars": swe.MARS,
    "Jupiter": swe.JUPITER,
    "Saturn": swe.SATURN,
    "Uranus": swe.URANUS,
    "Neptune": swe.NEPTUNE,
    "Pluto": swe.PLUTO,
}


def get_coordinates(city):
    geolocator = Nominatim(user_agent="astro_app")
    location = geolocator.geocode(city)
    return location.latitude, location.longitude


def zodiac_sign(degree):
    sign_index = int(degree / 30)
    return SIGNS[sign_index]


def calculate_chart(date, time, city):
    lat, lon = get_coordinates(city)

    dt = datetime.datetime.strptime(date + " " + time, "%Y-%m-%d %H:%M")

    utc = pytz.utc.localize(dt)

    jd = swe.julday(utc.year, utc.month, utc.day, utc.hour + utc.minute / 60)

    results = {}

    for planet, code in PLANETS.items():
        pos = swe.calc_ut(jd, code)

        degree = pos[0][0]

        sign = zodiac_sign(degree)

        results[planet] = (degree, sign)

    return results


def draw_chart(results):
    angles = []
    labels = []

    for planet in results:
        degree = results[planet][0]

        angles.append(degree)

        labels.append(planet)

    plt.figure(figsize=(6, 6))
    ax = plt.subplot(111, polar=True)

    for i, angle in enumerate(angles):
        ax.scatter(angle * 3.14159 / 180, 1)

        ax.text(angle * 3.14159 / 180, 1.1, labels[i])

    ax.set_rticks([])
    plt.show()


def generate():
    date = date_entry.get()
    time = time_entry.get()
    city = city_entry.get()

    chart = calculate_chart(date, time, city)

    text.delete("1.0", tk.END)

    for planet in chart:
        deg, sign = chart[planet]

        text.insert(tk.END, f"{planet}: {sign} ({deg:.2f}°)\n")

    draw_chart(chart)


root = tk.Tk()
root.title("Natal Chart Calculator")

frame = ttk.Frame(root, padding=20)
frame.grid()

ttk.Label(frame, text="Date (YYYY-MM-DD)").grid(column=0, row=0)
date_entry = ttk.Entry(frame)
date_entry.grid(column=1, row=0)

ttk.Label(frame, text="Time (HH:MM)").grid(column=0, row=1)
time_entry = ttk.Entry(frame)
time_entry.grid(column=1, row=1)

ttk.Label(frame, text="City").grid(column=0, row=2)
city_entry = ttk.Entry(frame)
city_entry.grid(column=1, row=2)

btn = ttk.Button(frame, text="Calculate", command=generate)
btn.grid(column=0, row=3, columnspan=2)

text = tk.Text(frame, height=12, width=40)
text.grid(column=0, row=4, columnspan=2)

root.mainloop()
