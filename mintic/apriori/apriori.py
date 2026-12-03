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



def support(transactions, itemset): # (datos/tickets, list of sets para comprobar)
    if len(transactions) == 0:
        raise ValueError("Agrega una lista con datos")

    total = len(transactions)
    contador = 0
    objetivo = set(itemset)

    for ticket in transactions:
      if objetivo.issubset(ticket):
        contador += 1
            
    return contador / total


#datos = load_transactions("groceries.csv")
#support(datos, {'yogurt', 'coffee', 'tropical fruit'})
