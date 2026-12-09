
import tkinter as tk
from tkinter import messagebox
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def obtine_vremea(oras):

    url = "https://api.openweathermap.org/data/2.5/weather"

    parametri = {
        "q": oras,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ro"
    }

    raspuns = requests.get(
        url,
        params=parametri,
        timeout=15
    )

    raspuns.raise_for_status()

    date = raspuns.json()

    temperatura = date["main"]["temp"]
    umiditate = date["main"]["humidity"]
    descriere = date["weather"][0]["description"]
    viteza_vant = date["wind"]["speed"]

    return temperatura, umiditate, descriere, viteza_vant

def verifica_meteo():

    oras = entry_oras.get().strip()

    if not oras:
        messagebox.showwarning(
            "Atentie",
            "Introdu un oras!"
        )
        return

    if not API_KEY:
        messagebox.showerror(
            "Eroare",
            "Nu ai configurat cheia API!"
        )
        return

    try:

        temperatura, umiditate, descriere, vant = obtine_vremea(oras)

        rezultat_label.config(
            text=f"""
Oras: {oras}

Temperatura: {temperatura} °C

Vremea: {descriere}

Umiditate: {umiditate} %

Viteza vantului: {vant} m/s
"""
        )

    except requests.exceptions.HTTPError as eroare:

        if eroare.response.status_code == 404:
            messagebox.showerror(
                "Eroare",   
                "Orasul nu a fost gasit!"
            )
        elif eroare.response.status_code == 401:
            messagebox.showerror(
                "Eroare",
                "Cheia API este invalida sau inca nu este activa!"
            )

aplicatie = tk.Tk()

aplicatie.title("Aplicatie Meteo")
aplicatie.geometry("450x450")
aplicatie.resizable(False, False)

titlu = tk.Label(
    aplicatie,
    text="APLICATIE METEO",
    font=("Arial", 20, "bold")
)

titlu.pack(pady=20)

oras_label = tk.Label(
    aplicatie,
    text="Introdu orasul:",
    font=("Arial", 12)
)

oras_label.pack(pady=5)

entry_oras = tk.Entry(
    aplicatie,
    font=("Arial", 14),
    width=25
)

entry_oras.pack(pady=10)

buton = tk.Button(
    aplicatie,
    text="VERIFICA VREMEA",
    font=("Arial", 12, "bold"),
    command=verifica_meteo,
    bg="#2196F3",
    fg="white",
    padx=15,
    pady=10
)

buton.pack(pady=20)

rezultat_label = tk.Label(
    aplicatie,
    text="Aici vor aparea informatiile meteo",
    font=("Arial", 12),
    justify="left"
)

rezultat_label.pack(pady=15)

aplicatie.mainloop()
