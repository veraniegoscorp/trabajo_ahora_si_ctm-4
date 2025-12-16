import re
"""
^               -> inicio de la cadena
[\w\.-]+        -> uno o más caracteres alfanuméricos, guion bajo (_), punto (.) o guion (-)
@               -> símbolo arroba obligatorio
[\w\.-]+        -> dominio (gmail, outlook, etc.)
\.              -> punto literal
\w+             -> extensión (com, net, org, etc.)
$               -> fin de la cadena
"""
EMAIL_REGEX = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")

def validar_email(email: str) -> bool:
    return bool(EMAIL_REGEX.match(email))
# pasa a bolaneo, si cumple los requerimientos tira true y si no cumple tira false