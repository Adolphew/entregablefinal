import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

datos = {
    "Producto" : ["Galletas" , "Pan" , "Gaseosas" , "Snack" , "Audifonos"],
    "Precio $" : [30 , 25 , 5 , 6 , 60],
    "Cantidad" : [15 , 21 , 8 , 34 , 30],
    "Ciudad" : ["Cusco" , "Trujillo" , " Chancay" , "Lima" , "Huaraz"]
}

df = pd.DataFrame(datos)

#------Manipulacion de Datos con Pandas-----
df["Ventas"] = df["Precio $"] * df["Cantidad"]
print(df)

promedio_ventas = df["Ventas"]. mean()   
Venta_maxima = df ["Ventas"]. max() 
Venta_minima = df["Ventas"]. min()  
Total_ventas = df ["Ventas"]. sum()  

print ( "Promedio de Ventas: " , promedio_ventas)  
print ("Ventas maximo" , Venta_maxima )
print (" Ventas minimo" , Venta_minima)
print (" Ventas total " , Total_ventas)

#----------------Filtro de datos --------------------------
P_lima = df [ df ["Ciudad"] == "Lima"]
print(P_lima)

P_ventas = df [df["Ventas"]> 1000 ]
print(P_ventas)

P_ventas_menor = df [df["Ventas"]< 5 ]
print(P_ventas_menor)

#-------------- Calcular con Numpy --------------------
ventas_array = np.array(df["Ventas"])

media_ventas = np.mean(ventas_array)
desviacion_ventas = np.std(ventas_array)
mediana_ventas = np.median(ventas_array)
moda_ventas = np.amin(ventas_array) 

print(f"Media: {media_ventas:.2f}")
print(f"Desviación estándar: {desviacion_ventas:.2f}")
print(f"Valor Mediana: {mediana_ventas}")
print(f"Valor Mínimo: {moda_ventas}")  

ventas_por_ciudad = df.groupby("Ciudad")["Ventas"].sum()

#  Grafico de barras individual-------------------------
plt.figure(figsize=(10, 6))
plt.bar(df["Producto"], df["Ventas"], color=['red' , 'orange' , 'yellow' , 'blue' , 'green'], edgecolor='navy')
plt.title('Ventas por Producto', fontsize=16, fontweight='bold')
plt.xlabel('Producto')
plt.ylabel('Ventas ($)')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#  Grafico de linea individual ----------------------------
plt.figure(figsize=(10, 6))
plt.plot(df["Producto"], df["Cantidad"], marker='o', linewidth=2, 
         markersize=10, color='red', markerfacecolor='yellow', markeredgecolor='darkred')
plt.title('Cantidad Vendida por Producto', fontsize=16, fontweight='bold')
plt.xlabel('Producto')
plt.ylabel('Cantidad')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

#  Grafico de pastel individual ---------------------------------------
plt.figure(figsize=(8, 8))
plt.pie(ventas_por_ciudad.values, 
        labels=ventas_por_ciudad.index, 
        autopct='%1.1f%%',
        startangle=90, 
        colors=['gold', 'blue', 'lightskyblue', 'lightgreen', 'purple'],  
        shadow=True)
plt.title('Distribución de Ventas por Ciudad', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()


#  GRAFICO DE DISPERSION ---------------------------
plt.figure(figsize=(10, 6))
scatter = plt.scatter(df["Precio $"], df["Cantidad"], 
                      s=df["Ventas"]*2,  
                      c=df["Ventas"],    
                      alpha=0.7, 
                      edgecolors='black', 
                      linewidth=1)
plt.tight_layout()
plt.show()


# ------------------------ PREGUNTAS A RESPONDER --------------------------------

#¿Qué producto genera mayores ventas?
# el producto que genero mas ventas fue los audifonos, con un total de 1800 de ganancia  teniendo casi un 60%

#¿Qué ciudad tiene mayor volumen de ventas?
#la ciudad con mayor numero de ventas fue  huaraz   esto solo es por la venta de audifonos

#¿Cuál es el promedio de ventas?
#el promedio de ventas por producto es de 603.80 soles.

#¿Existe mucha variación en las ventas?
#si, existe una variación muy alta las ventas van desde un mínimo de 40s de gaseosas  hasta un máximo de 1800s de audifonos.
# la diferencia de $1760 confirma la alta variabilidad.

#¿Qué producto debería promocionarse más según los datos?
#el producto con mayor potencial para promocionar son los  snack  por la alta demanda ya que tiene mas ventas mas altas.






