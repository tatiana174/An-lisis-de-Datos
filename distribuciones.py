import pandas as pd
import matplotlib.pyplot as plt 

df = pd.read_excel("Distribuciones.xlsx")
df2 = pd.read_excel("Profesiones.xlsx")

print(df)
df['Edad'].hist()

plt.title("Histograma de Edad")
plt.xlabel("Edad")
plt.ylabel("Frecuencia")
plt.show()

dfDistribucionEdadXGenero = df.groupby("Genero").agg(conteoGenero = ('Genero','count'),promedioEdades = ('Edad','mean'))
print(dfDistribucionEdadXGenero)

plt.scatter(df["Nombre"],df["Edad"],color="red",marker="o")
plt.title("Dispersion de la Edad")
plt.xlabel("Personas")
plt.ylabel("Edad")
plt.show()

#Aca uni los dos dataframes para sacar un consolidado
dfUnidos = pd.concat([df,df2])
print(dfUnidos)