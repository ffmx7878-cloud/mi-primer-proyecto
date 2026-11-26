import random
import os
import datetime

frases = [
    "El código que escribes hoy es el futuro que construyes mañana.",
    "La persistencia es la clave de todo gran hacker.",
    "No te detengas hasta que estés orgulloso de tu trabajo.",
    "Cada error es una oportunidad de aprendizaje, no un fallo.",
    "Tu única competencia es quien eras ayer."
]

def hacker_status():
    print(f"--- [STATUS REPORT: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ---")
    print("Sistema operativo: Linux (Alpine)")
    print("Estado de conexión: Activo")
    print("Nivel de motivación: Óptimo")
    print("-" * 40)

print(f"\n[!] {random.choice(frases)}\n")
hacker_status()
