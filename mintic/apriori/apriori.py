import pandas as pd
import csv


def load_transactions(archivo):
    datos = []
    with open (f"{archivo}", mode="r", encoding="utf-8", newline="") as archivo: # r de lectura
        lector = csv.reader(archivo)
        for fila in lector:
            datos.append(set(fila))
    return datos

#len(load_transactions("groceries.csv"))

