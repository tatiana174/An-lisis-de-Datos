import pandas as pd 

estudiantes = []
edades = [23,15,56,78,31]
#estudiantes = ['Jorge','Alejandra','Luis','Ana']

dataframe1 = [{
    "nombre":"jorge", 
    "edad": 31
},{
    "nombre":"Alejandra", 
    "edad": 15
},{
    "nombre":"Luis", 
    "edad": 24
},{
    "nombre":"Ana", 
    "edad": 49
}
]

dataframe2 = {
    'Nombres': ['Jorge','Alejandra',"Esteban"],
    'Edades': [31,30,22]

}
personas = pd.DataFrame(dataframe2)
print(personas)

personas.to_excel('personasMartes.xlsx')
personas.to_csv('personasMartes.csv')
personas.to_json('personasMartes.json')

print(dataframe1)
print("Acá se imprimen sin registros")
print(estudiantes)

estudiantes.append('Javier')
estudiantes.append('Luisa')
estudiantes.append('Andres')
estudiantes.append('Diana')
estudiantes.append('Jaime')
print("Acá se imprime con  registros")
print(estudiantes)
contador = 0
for elemento in estudiantes:
    contador= contador + 1
    print(contador,"El estudiante es: ",elemento)


print("El numero de elementos de la lista es: ",contador)

numeroIngresado = int(input("Ingrese el numero del que desea la tabla de multiplicar: "))

contador2 = 1
print("----Tabla de multiplicar----")
while contador2 < 11:
    print(contador2)
    print("El resultado es: ",(numeroIngresado*contador2))
    contador2 = contador2 + 1

contadorEdades = 0
sumarEdades = 0
for edad in edades:
    contadorEdades = contadorEdades + 1
    sumarEdades = sumarEdades + edad

print(contadorEdades)
print(sumarEdades)

promedio = float(sumarEdades/contadorEdades)
print(promedio)

edadesSerie = pd.Series(edades)
promedioserieEdades = edadesSerie.mean()
maxiaoSerLeEdades = edadesSerie.max()
mininoserteldades = edadesSerie.min()
sumatoriaserletdades = edadesSerie.sum()
desviacionistandar = edadesSerie.std()

print(promedioserieEdades)
print (maxiaoSerLeEdades) 
print(mininoserteldades)
print(sumatoriaserletdades)
print(contadorEdades)
print(desviacionistandar)



