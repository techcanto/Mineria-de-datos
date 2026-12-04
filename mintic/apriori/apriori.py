import pandas as pd
import csv
from itertools import combinations
import matplotlib.pyplot as plt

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









def apriori(transactions, min_support=0.05, max_len=None, verbose=False): # (datos, )
  if not 0 < min_support <= 1:
    raise ValueError("min_support debe ser mayor que 0 y menor o igual a 1.")

  if max_len is not None and max_len < 1:
    return pd.DataFrame(columns=["itemsets", "support"])

  if not transactions:
    return pd.DataFrame(columns=["itemsets", "support"])

  unicos = []
  for ticket in transactions:
    for item in ticket:
      if item not in unicos:
        unicos.append(item)

  frecuentes_nivel = []
  todos_frecuentes = []

  for item in unicos:
    candidato = frozenset([item])
    sop = support(transactions, candidato)
    if sop >= min_support:
      frecuentes_nivel.append(candidato)
      todos_frecuentes.append({"itemsets": candidato, "support": sop})

  if verbose:
    print(
        f"Nivel 1: {len(unicos)} candidatos, {len(frecuentes_nivel)} frecuentes"
    )

  k = 2
  while frecuentes_nivel:
    if max_len is not None and k > max_len:
      break

    # 1. Unión de frecuentes de tamaño k - 1
    candidatos = set()
    for a, b in combinations(frecuentes_nivel, 2):
      union = a | b
      if len(union) == k:
        candidatos.add(union)

    # 2. Poda: todos los subconjuntos de tamaño k - 1 deben ser frecuentes
    frecuentes_previos = set(frecuentes_nivel)
    sobrevivientes = []
    for cand in candidatos:
      subconjuntos_validos = all(
          frozenset(sub) in frecuentes_previos
          for sub in combinations(cand, k - 1)
      )
      if subconjuntos_validos:
        sobrevivientes.append(cand)

    # 3. Soporte solo para sobrevivientes
    siguientes_frecuentes = []
    for cand in sobrevivientes:
      sop = support(transactions, cand)
      if sop >= min_support:
        siguientes_frecuentes.append(cand)
        todos_frecuentes.append({"itemsets": cand, "support": sop})

    if verbose:
      print(
          f"Nivel {k}: {len(candidatos)} candidatos,"
          f" {len(siguientes_frecuentes)} frecuentes"
      )

    frecuentes_nivel = siguientes_frecuentes
    k += 1

  df = pd.DataFrame(todos_frecuentes, columns=["itemsets", "support"])
  if not df.empty:
    df = df.sort_values(by="support", ascending=False).reset_index(drop=True)

  return df






def plot_itemsets(frequent_itemsets, top_n=10):
  if frequent_itemsets is None or frequent_itemsets.empty or top_n <= 0:
    print("No hay itemsets frecuentes para graficar.")
    return None

  subset = frequent_itemsets.head(top_n)

  # Convertir cada frozenset en texto, ej. "whole milk, yogurt"
  etiquetas = [", ".join(sorted(itemset)) for itemset in subset["itemsets"]]
  soportes = subset["support"].tolist()

  fig, ax = plt.subplots(figsize=(8, max(4, len(subset) * 0.5)))

  # Invertimos para que el mayor soporte aparezca arriba
  ax.barh(etiquetas[::-1], soportes[::-1])

  ax.set_xlabel("Soporte")
  ax.set_ylabel("Itemsets")
  ax.set_title(f"Top {len(subset)} itemsets frecuentes por soporte")

  plt.tight_layout()
  plt.show()
  return None




# datos = load_transactions("groceries.csv")

# df = apriori(datos)

# plot_itemsets(df)
