#FMDM
# Tuplas en Python
# Codigo en el programa y el color
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
import pyfiglet

# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Definimos tuplas con los nombres de empleados presentes por dia
Lunes = ("Flor", "Mario", "Abigail", "Edder", "Eddy")
martes = ("Flor", "Mario", "Abigail","Damian","Gabriel")
miercoles = ("Flor", "Mario", "Abigail","Edder", "Eddy")
jueves = ("Flor", "Mario", "Abigail", "Damian", "Monica")
viernes = ("Flor", "Mario", "Abigail","Angel","Monica")

# Solicitamos al usuario el nombre del empleado a revisar
nombre = input("\n Ingrese el nombre del empleado para revisar su asistencia:")
# Inicializamos el contador de dias presente
presente = 0
# Verificamos si el empleado estuvo presente cada día
if nombre in Lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1
#Mostramos cuantos días asistio el empleado
    print(f"2 {nombre} asistio {presente} dias esta semana.")
