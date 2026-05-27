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
print(Fore.RED + titulo + Style.RESET_ALL)

# Tupla que contiene los salarios de los empleados
salarios = (5500, 6200, 4800, 7100, 5900)

# Inicializamos la suma total
total = 0

# Recorremos la tupla y sumamos cada salario
for salario in salarios:
    total += salario

# Mostramos el total acumulado
print("\n 📊Total de salarios a pagar este mes: Q", total)

