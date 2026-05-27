#FMDM
#Con este codigo configuramos las letras que saldran
# en el programa y el color
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

#Creamos una tupla con los nombres de empleados autorizados
empleados_autorizados = ("Mario", "Damian", "Melody", "Abigail", "Elias", "Carmen", "Eddy", "Marvin", "Diego", "Flor")

#Mensaje de bienvenida al sistema
print("🔐 Verificacion de acceso al sistema")

#Solicitamos el nombre del usuario
nombre = input("Ingrese su nombre: ")

# Verificamos si el nombre esta dentro de la tupla
if nombre in empleados_autorizados:
    # Si esta, damos acceso
    print(f" ✅Acceso concedido {nombre}")
else:
    #Si no está, denegamos acceso
    print("❌ Acceso denegado. Usuario no autorizado.")

