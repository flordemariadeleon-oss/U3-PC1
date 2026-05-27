#FMDM
# Tuplas en Python
# en el programa y el color
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
import pyfiglet

# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(Fore.RED + titulo + Style.RESET_ALL)

# Creamos una tupla de tuplas, cada una con nombre y precio de producto
productos = (("Celular Xiaomi", 1403), ("Celular Samsung Galaxy S25", 10626), ("Tablet Apple", 3462), ("Notebook ", 7522),("Resident Evil", 693),("Audifonos JBL",1958),("Bocina JBL",677),("Tarjeta de Video",11286),("Router Marca ASUS",1760),("Base de Carga",1188))

# Mostramos titulo del listado
print("\n Lista de productos tecnológicos disponibles:")

# Recorremos la tupla principal con un ciclo
for producto, precio in productos:
    # Imprimimos cada producto con su precio formateado
    print(f"- {producto}: Q{precio}")