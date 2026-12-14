import time


def animacion_cargando(n):
    simbolos = ["|", "/", "-", "\\"]
    tiempo_fin = time.time() + n
    indice = 0

    while time.time() < tiempo_fin:
        simbolo = simbolos[indice % len(simbolos)]
        print(f"\rCargando... {simbolo}", end="", flush=True)
        indice += 1
        time.sleep(0.1)

    # Limpia la línea al terminar
    print("\r¡Carga completada!   ")
