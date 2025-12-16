import re
# RUT formato esperado "12345678-5" o "12.345.678-5"
def limpiar_rut(rut: str) -> str:
    return re.sub(r'[^0-9kK]', '', rut)

def calcular_dv(rut_sin_dv: str) -> str:
    # algoritmo módulo 11
    reversed_digits = map(int, reversed(rut_sin_dv))
    factors = [2,3,4,5,6,7]
    s = 0
    factor_idx = 0
    for d in reversed_digits:
        s += d * factors[factor_idx]
        factor_idx = (factor_idx + 1) % len(factors)
    dv = 11 - (s % 11)
    if dv == 11:
        return "0"
    if dv == 10:
        return "K"
    return str(dv)

def validar_rut(formatted_rut: str) -> bool:
    rut = formatted_rut.replace(".", "").replace("-", "")
    if len(rut) < 2:
        return False
    cuerpo, dv = rut[:-1], rut[-1].upper()
    calc = calcular_dv(cuerpo)
    return calc == dv
 