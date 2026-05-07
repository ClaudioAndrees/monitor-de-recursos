import psutil
import shutil
 
 
#Límites permitidos
limiteRam = 80
limiteDisco = 100
#input de ingreso
opcion = input("¿Qué desea revisar? (ram/disco/todo)")
 
 
#Información del disco
total, usado, libre = shutil.disk_usage("/")
#Información de la memoria RAM
memoria = psutil.virtual_memory()
 
 
if opcion == "disco" or opcion == "todo":
    #Mostrar resultados del disco duro
    print("Información del sistema")
    print(f"Disco Total: {total / (1024**3):.2f} GB")
    print(f"Disco Libre: {libre / (1024**3):.2f} GB")
    print("El sistema está funcionando correctamente")
if opcion == "ram" or opcion == "todo":
    #mostrar resultados de la memoria RAM
    print(f"Memoria Total: {memoria.total / (1024**3):.2f} GB")
    print(f"Memoria Disponible: {memoria.available / (1024**3):.2f} GB")
    print(f"Memoria Usada: {memoria.used / (1024**3):.2f} GB")
    print(f"Porcentaje Usado: {memoria.percent}%")
else:
    print("Error, no se encontró la opción")