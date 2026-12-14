import hashlib
import defi


def _hash_contrasena(contrasena: str) -> str:
    """Genera un hash SHA-256 de la contraseña."""
    return hashlib.sha256(contrasena.encode("utf-8")).hexdigest()


def registrarse() -> str | None:
    """Registra una nueva cuenta en data.json y devuelve el nombre de usuario."""
    cuentas = defi.leer_data_json()

    usuario = input("Ingresa un nombre de usuario: ").strip()
    if not usuario:
        print("El nombre de usuario no puede estar vacío.")
        return None

    if usuario in cuentas:
        print("Ese usuario ya existe. Intenta iniciar sesión.")
        return None

    contrasena = input("Ingresa una contraseña: ").strip()
    if not contrasena:
        print("La contraseña no puede estar vacía.")
        return None

    cuentas[usuario] = {
        "contrasena": _hash_contrasena(contrasena),
    }
    defi.escribir_data_json(cuentas)
    print(f"Cuenta '{usuario}' registrada con éxito.")
    return usuario


def iniciar_sesion() -> str | None:
    """Valida credenciales contra data.json y devuelve el nombre de usuario."""
    cuentas = defi.leer_data_json()

    if not cuentas:
        print("No hay cuentas registradas todavía. Regístrate primero.")
        return None

    usuario = input("Usuario: ").strip()
    contrasena = input("Contraseña: ").strip()

    cuenta = cuentas.get(usuario)
    if not cuenta or cuenta.get("contrasena") != _hash_contrasena(contrasena):
        print("Usuario o contraseña incorrectos.")
        return None

    print(f"¡Bienvenido de nuevo, {usuario}!")
    return usuario
