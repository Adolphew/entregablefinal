import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import random

# Configurar semilla para reproducibilidad
np.random.seed(42)
random.seed(42)

# Crear dataset más grande
n_productos = 10
n_ciudades = 5
n_regiones = 30
n_filas = 100  # Número de registros

# 1. Lista de productos
productos = [
    "Laptop", "Celulares", "Tablet", "Auriculares", "Smartwatch",
    "Teclado", "Mouse", "Monitor", "Impresora", "Cámara"
]

# 2. Lista de ciudades por región
ciudades_por_region = {
    "Norte": ["Trujillo", "Chiclayo", "Piura", "Tumbes", "Cajamarca"],
    "Sur": ["Arequipa", "Cusco", "Tacna", "Moquegua", "Puno"],
    "Centro": ["Lima", "Callao", "Huancayo", "Ica", "Ayacucho"],
    "Oriente": ["Iquitos", "Pucallpa", "Tarapoto", "Puerto Maldonado", "Tingo María"],
    "Occidente": ["Huacho", "Barranca", "Huarmey", "Casma", "Chimbote"]
}

# 3. Generar datos aleatorios
data = []

for i in range(n_filas):
    # Seleccionar producto aleatorio
    producto = random.choice(productos)
    
    # Definir precio según producto (rangos realistas)
    if producto == "Laptop":
        precio = random.randint(1500, 3500)
    elif producto == "Celulares":
        precio = random.randint(800, 2000)
    elif producto == "Tablet":
        precio = random.randint(400, 1200)
    elif producto == "Auriculares":
        precio = random.randint(50, 300)
    elif producto == "Smartwatch":
        precio = random.randint(200, 800)
    elif producto == "Teclado":
        precio = random.randint(30, 150)
    elif producto == "Mouse":
        precio = random.randint(20, 100)
    elif producto == "Monitor":
        precio = random.randint(400, 1500)
    elif producto == "Impresora":
        precio = random.randint(150, 600)
    else:  # Cámara
        precio = random.randint(300, 1200)
    
    # Cantidad vendida
    cantidad = random.randint(1, 50)
    
    # Seleccionar región y ciudad
    region = random.choice(list(ciudades_por_region.keys()))
    ciudad = random.choice(ciudades_por_region[region])
    

    
    # Cliente (opcional)
    cliente = f"Cliente_{random.randint(1, 100)}"
    
    # Método de pago
    metodo_pago = random.choice(["Efectivo", "Tarjeta", "Transferencia", "Yape"])
    
    data.append({
        "Producto": producto,
        "Precio": precio,
        "Cantidad": cantidad,
        "Region": region,
        "Ciudad": ciudad,
        "Cliente": cliente,
        "MetodoPago": metodo_pago
    })

# Crear DataFrame---------------------------------
df = pd.DataFrame(data)


df["Ventas"] = df["Precio"] * df["Cantidad"]


print("=" * 60)
print("DATASET DE VENTAS - INFORMACIÓN GENERAL")
print("=" * 60)
print(f"Total de registros: {len(df)}")
print(f"Productos únicos: {df['Producto'].nunique()}")
print(f"Regiones: {df['Region'].unique().tolist()}")
print(f"Ciudades únicas: {df['Ciudad'].nunique()}")
print(f"Métodos de pago: {df['MetodoPago'].unique().tolist()}")
print("\nPrimeras 10 filas:")
print(df.head(10))

# Estadísticas descriptivas
print("\n" + "=" * 60)
print("ESTADÍSTICAS DESCRIPTIVAS")
print("=" * 60)
print(df[['Precio', 'Cantidad', 'Ventas']].describe())

# Ventas totales por categorías
print("\n" + "=" * 60)
print("VENTAS POR CATEGORÍA")
print("=" * 60)

# Por producto
ventas_producto = df.groupby("Producto")["Ventas"].agg(['sum', 'mean', 'count']).sort_values('sum', ascending=False)
print("\nVentas por Producto:")
print(ventas_producto)

# Por región
ventas_region = df.groupby("Region")["Ventas"].sum().sort_values(ascending=False)
print("\nVentas por Región:")
print(ventas_region)

# Por ciudad
ventas_ciudad = df.groupby("Ciudad")["Ventas"].sum().sort_values(ascending=False)
print("\nTop 10 Ciudades con más ventas:")
print(ventas_ciudad.head(10))

# Por método de pago
ventas_pago = df.groupby("MetodoPago")["Ventas"].sum()
print("\nVentas por Método de Pago:")
print(ventas_pago)

# ============ VISUALIZACIONES ============
print("\n" + "=" * 60)
print("GENERANDO VISUALIZACIONES...")
print("=" * 60)

# Configurar estilo
plt.style.use('seaborn-v0_8-darkgrid')

# Figura 1: Barras - Top 10 productos por ventas
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('ANÁLISIS DE VENTAS - DATASET COMPLETO', fontsize=16, fontweight='bold')

# 1. Top productos por ventas
top_productos = df.groupby("Producto")["Ventas"].sum().sort_values(ascending=True).tail(10)
axes[0, 0].barh(top_productos.index, top_productos.values, color='skyblue')
axes[0, 0].set_title('Top Productos por Ventas Totales', fontweight='bold')
axes[0, 0].set_xlabel('Ventas ($)')

# 2. Ventas por región
ventas_region.plot(kind='bar', ax=axes[0, 1], color=['red', 'blue', 'green', 'orange', 'purple'])
axes[0, 1].set_title('Ventas por Región', fontweight='bold')
axes[0, 1].set_ylabel('Ventas ($)')
axes[0, 1].tick_params(axis='x', rotation=45)

# 3. Distribución de precios
axes[0, 2].hist(df["Precio"], bins=20, color='green', edgecolor='black', alpha=0.7)
axes[0, 2].set_title('Distribución de Precios', fontweight='bold')
axes[0, 2].set_xlabel('Precio ($)')
axes[0, 2].set_ylabel('Frecuencia')
axes[0, 2].axvline(df["Precio"].mean(), color='red', linestyle='dashed', linewidth=2, label=f'Media: ${df["Precio"].mean():.0f}')
axes[0, 2].legend()

# 4. Gráfico de dispersión: Precio vs Cantidad
scatter = axes[1, 0].scatter(df["Precio"], df["Cantidad"], 
                            c=df["Ventas"], s=df["Cantidad"]*10, 
                            cmap='viridis', alpha=0.6, edgecolors='black', linewidth=0.5)
axes[1, 0].set_title('Precio vs Cantidad (color = Ventas)', fontweight='bold')
axes[1, 0].set_xlabel('Precio ($)')
axes[1, 0].set_ylabel('Cantidad')
plt.colorbar(scatter, ax=axes[1, 0], label='Ventas ($)')

# 5. Ventas por método de pago
ventas_pago.plot(kind='pie', ax=axes[1, 1], autopct='%1.1f%%', 
                colors=['gold', 'lightcoral', 'lightskyblue', 'lightgreen'])
axes[1, 1].set_title('Ventas por Método de Pago', fontweight='bold')
axes[1, 1].set_ylabel('')

# 6. Boxplot de ventas por región
df.boxplot(column='Ventas', by='Region', ax=axes[1, 2])
axes[1, 2].set_title('Distribución de Ventas por Región', fontweight='bold')
axes[1, 2].set_ylabel('Ventas ($)')
axes[1, 2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

# Figura 7: Análisis temporal y adicional
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

print("\n" + "=" * 60)
print("ANÁLISIS ADICIONAL")
print("=" * 60)


# Correlaciones
print("\nCorrelaciones entre variables numéricas:")
print(df[['Precio', 'Cantidad', 'Ventas']].corr())

