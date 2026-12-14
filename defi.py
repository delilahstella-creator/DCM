import json
import time
from pathlib import Path

RUTA_DATA = Path(__file__).resolve().parent / "data" / "data.json"


def asegurar_data_json() -> Path:
    """Crea la carpeta data/ y el archivo data.json con {} si no existen."""
    RUTA_DATA.parent.mkdir(parents=True, exist_ok=True)
    if not RUTA_DATA.exists() or RUTA_DATA.stat().st_size == 0:
        with open(RUTA_DATA, "w", encoding="utf-8") as f:
            json.dump({}, f, indent=4, ensure_ascii=False)
    return RUTA_DATA


def leer_data_json() -> dict:
    """Lee y devuelve el contenido de data.json como diccionario."""
    ruta = asegurar_data_json()
    with open(ruta, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def escribir_data_json(datos: dict) -> None:
    """Escribe (o sobrescribe) el diccionario completo en data.json."""
    RUTA_DATA.parent.mkdir(parents=True, exist_ok=True)
    with open(RUTA_DATA, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)
import json
from pathlib import Path

RUTA_DATA = Path(__file__).resolve().parent / "data" / "data.json"


def asegurar_data_json() -> Path:
    """Crea la carpeta data/ y el archivo data.json con {} si no existen."""
    RUTA_DATA.parent.mkdir(parents=True, exist_ok=True)
    if not RUTA_DATA.exists() or RUTA_DATA.stat().st_size == 0:
        with open(RUTA_DATA, "w", encoding="utf-8") as f:
            json.dump({}, f, indent=4, ensure_ascii=False)
    return RUTA_DATA


def leer_data_json() -> dict:
    """Lee y devuelve el contenido de data.json como diccionario."""
    ruta = asegurar_data_json()
    with open(ruta, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def escribir_data_json(datos: dict) -> None:
    """Escribe (o sobrescribe) el diccionario completo en data.json."""
    RUTA_DATA.parent.mkdir(parents=True, exist_ok=True)
    with open(RUTA_DATA, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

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
