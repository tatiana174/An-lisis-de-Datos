import pandas as pd
import matplotlib.pyplot as plt


#En este fragmento estamos leyendo los datos del excel
datos = pd.read_excel("Personas.xlsx")

#Mostramos las estadisticas del conjunto de datos
#print(datos.describe())

#print("Mostrar edad maxima en mi conjunto de datos")
#print(datos['Edad'].max())

def suma(numero1,numero2):
    resultado = numero1+numero2
    return resultado

def menu(datos):   
    while(True):
      print("Menu de opciones")
      print("1. Eliminar datos nulos")
      print("2. Eliminar datos duplicados")
      print("3. Mostrar datos")
      print("4. Mostrar grafico")
      print("5. Mostrar grafico datos excel")
      print("6. Realizar suma")
      print("7. Salir")
      opcion = input("Ingrese la opcion")
      if opcion == "1":
       print("La persona eligio eliminar datos nulos")
       datos = datos.dropna()
      elif opcion == "2":
       print("La persona eligio eliminar datos duplicados")
       datos = datos.drop_duplicates()
      elif opcion == "3":
       print("La persona eligio mostrar datos")
       print(datos)
      elif opcion == "4":
       print("La persona eligio mostrar grafico")
       nombresPersonas = ["Ana","Jorge","Luis"]
       edadPersonas = [24,31,65]
       plt.bar(nombresPersonas,edadPersonas,color='orange')
       plt.title("Edades de las personas registradas")
       plt.xlabel("Nombres")
       plt.ylabel("Edad")
       plt.show()
      elif opcion == "5":
       print("La persona eligio mostrar grafico excel")
       plt.bar(datos['Nombre'],datos['Edad'],color='magenta')
       plt.title("Edades de las personas registradas")
       plt.xlabel("Nombres")
       plt.ylabel("Edad")
       plt.show()
      elif opcion == "6":
       print("La persona eligio realizar una suma")
       numero1 = int(input("Ingrese el numero 1: "))
       numero2 = int(input("Ingrese el numero 2: "))
       resultado = suma(numero1,numero2)
       print(resultado*5)
       print(resultado)
      elif opcion == "7":
       print("La persona eligio salir")
       break
      else:
       print("Elija una opcion valida")

menu(datos)
