import defi 
import account as accc
import time

#HERE STARTS THE SCRIPT
print("=================================")
print("      Bienvenido a DCM")
print("=================================")

defi.asegurar_data_json()

usuario_actual = None

while usuario_actual is None:
    print("\n1. Registrarse")
    print("2. Iniciar sesión")
    opcion = input("Elige una opción (1/2): ").strip()

    if opcion == "1":
        usuario_actual = accc.registrarse()
    elif opcion == "2":
        usuario_actual = accc.iniciar_sesion()
    else:
        print("Opción no válida. Intenta de nuevo.")

print(f"\nSesión activa: {usuario_actual}")
