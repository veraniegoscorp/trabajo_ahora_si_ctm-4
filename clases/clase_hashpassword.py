import bcrypt
#instalar bcryp ingresando "pip install bcrypt" en la terminal
def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
"""
convierte la contraseña ingresada, con salt le agrega un valor aleatorio 
-password.encode('utf-8')
Convierte la contraseña de texto (str) a bytes, porque bcrypt trabaja con bytes.
-bcrypt.hashpw(...), Combina la contraseña + salt y Aplica el algoritmo bcrypt
para devolver el hash en bytes
-.decode('utf-8')
Convierte el hash a texto (str) para poder: Guardarlo en una base de datos por ejem.
"""

def check_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
"""
Recibe-password: contraseña ingresada por el usuario
hashed: hash almacenado en la base de datos
y devuelve true o false.
y el return compara el hash guardado con el hash que genera con la contraseña 
ingresada por el usuario.
"""