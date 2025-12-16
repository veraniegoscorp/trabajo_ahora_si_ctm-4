
import oracledb
from .conexion_oracle import obtener_conexion

def insertar_cliente(rut, nombre, email, contrasena_hash, nivel="General"):
    conexion = None
    cursor = None
    try:
        print("[DEBUG] conectar...")
        conexion = obtener_conexion()
        print("[DEBUG] conexión ok, crear cursor...")
        cursor = conexion.cursor()

        print("[DEBUG] pedir seq_cliente.NEXTVAL...")
        cursor.execute("SELECT seq_cliente.NEXTVAL FROM DUAL")
        id_cliente = cursor.fetchone()[0]
        print(f"[DEBUG] id_cliente = {id_cliente}")

        nivel_final = nivel if nivel in ("General", "estudiante") else "General"
        print(f"[DEBUG] insertar CLIENTE (rut={rut}, email={email}, nivel={nivel_final})...")

        
        cursor.execute("""
            INSERT INTO CLIENTE (
            ID_CLIENTE, RUT, NOMBRE, EMAIL,
            CONTRASENA_HASH, NIVEL, FECHA_REGISTRO
        ) VALUES (
            :id, :rut, :nombre, :email,
            :hash, :nivel, SYSDATE
          )
    """, {
         "id": id_cliente,
        "rut": rut,
        "nombre": nombre,
        "email": email,
        "hash": contrasena_hash,
        "nivel": nivel_final,
    })

        print("[DEBUG] insert ejecutado, hacer commit...")
        conexion.commit()
        print(f"Cliente creado con éxito! → ID: {id_cliente}")
        return id_cliente

    except oracledb.DatabaseError as e:
        # Mostrar detalle del error de Oracle
        err = e
        print(f"[ERROR] insertar_cliente: {err}")
        if conexion:
            try:
                conexion.rollback()
                print("[DEBUG] rollback hecho")
            except Exception as er2:
                print(f"[ERROR] rollback falló: {er2}")
        return None

    finally:
        if cursor:
            try:
                cursor.close()
                print("[DEBUG] cursor cerrado")
            except Exception as c_err:
                print(f"[WARN] cerrar cursor: {c_err}")
        if conexion:
            try:
                conexion.close()
                print("[DEBUG] conexión cerrada")
            except Exception as conn_err:
                print(f"[WARN] cerrar conexión: {conn_err}")




def seleccionar_clientes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("SELECT * FROM CLIENTE")
        clientes = cursor.fetchall()
        for cliente in clientes:
            print(cliente)

    except oracledb.DatabaseError as e:
        print(f"Error en la consulta: {e}")
        return []

    finally:
        cursor.close()
        conexion.close()


def actualizar_email_cliente(id_cliente, nuevo_email):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            UPDATE CLIENTE
            SET EMAIL = :nuevo_email
            WHERE ID_CLIENTE = :id_cliente
        """, {
            "nuevo_email": nuevo_email,
            "id_cliente": id_cliente
        })
        conexion.commit()
        print("Email del cliente actualizado correctamente.")

    except oracledb.DatabaseError as e:
        print(f"Error al actualizar el email del cliente: {e}")

    finally:
        cursor.close()
        conexion.close()


def eliminar_cliente(id_cliente):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            DELETE FROM CLIENTE
            WHERE ID_CLIENTE = :id_cliente
        """, {
            "id_cliente": id_cliente
        })
        conexion.commit()
        print("Cliente eliminado correctamente.")

    except oracledb.DatabaseError as e:
        print(f"Error al eliminar el cliente: {e}")

    finally:
        cursor.close()
        conexion.close()

