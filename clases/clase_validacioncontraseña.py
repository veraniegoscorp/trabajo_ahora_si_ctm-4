import re

PATRON_MINUSCULA = re.compile(r"[a-z]")
PATRON_MAYUSCULA = re.compile(r"[A-Z]")
PATRON_DIGITO = re.compile(r"\d")
PATRON_ESPECIAL = re.compile(r"[!@#$%^&*()\-_=+\[\]{};:,.<>?/|\\]")


def validar_contrasena(contrasena: str):
    motivos = []

    # Largo mínimo
    if len(contrasena) < 8:
        motivos.append("Debe tener al menos 8 caracteres.")

    # Largo máximo
    if len(contrasena) > 12:
        motivos.append("Debe tener 12 caracteres como máximo.")

    # Minúsculas
    if not PATRON_MINUSCULA.search(contrasena):
        motivos.append("Debe contener al menos una letra minúscula (a-z).")

    # Mayúsculas
    if not PATRON_MAYUSCULA.search(contrasena):
        motivos.append("Debe contener al menos una letra mayúscula (A-Z).")

    # Dígitos
    if not PATRON_DIGITO.search(contrasena):
        motivos.append("Debe contener al menos un dígito (0-9).")

    # Caracter especial
    if not PATRON_ESPECIAL.search(contrasena):
        motivos.append(
            "Debe contener al menos un carácter especial: !@#$%^&*()-_+=[]{};:,.<>?/|\\"
        )

    # Espacios
    if " " in contrasena:
        motivos.append("No debe contener espacios en blanco.")

    es_valida = len(motivos) == 0
    return es_valida, motivos

