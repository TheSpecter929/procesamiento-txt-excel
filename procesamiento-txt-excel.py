import pandas as pd
import re
import os

filas = []

with open("sub10881_1088.txt", encoding="latin-1") as macro:
    
    codigo_proveedor_actual = ""
    nombre_proveedor_actual = ""
    
    for line in macro:
        
        if "Proveedor:" in line:
            codigo_proveedor_actual = re.findall(r'\d+', line)[0]
            suma_codigo = line.find(codigo_proveedor_actual) + len(codigo_proveedor_actual)
            fin_nombre = line.find("Depto")
            if fin_nombre == -1:
                fin_nombre = len(line)
            nombre_proveedor_actual = line[suma_codigo:fin_nombre].strip()
            continue  

        SKU = line[0:9].strip()
        EAN = line[8:24].strip()
        Descripcion = line[24:62].strip()
        Piezas = line[90:104].strip()
        Valor = line[100:115].strip()
        
        if EAN.isdigit() and 8 <= len(EAN) <= 13:
            filas.append([
                EAN,
                SKU,
                Descripcion,
                Piezas,
                Valor,
                codigo_proveedor_actual,
                nombre_proveedor_actual
            ])

df = pd.DataFrame(filas, columns=[
    "EAN",
    "SKU",
    "Descripcion",
    "Piezas",
    "Valor",
    "CodigoProveedor",
    "NombreProveedor"
])

df.to_excel("tabla.xlsx", index=False)

os.startfile("tabla.xlsx")  