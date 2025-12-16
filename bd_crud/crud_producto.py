
import oracledb
from .conexion_oracle import obtener_conexion

def insertar_producto(codigo, nombre, precio_neto, estado):  # type: ignore
    conexion = None
    cursor = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()  # type: ignore
        cursor.execute("""
            INSERT INTO PRODUCTO (
                CODIGO_PRODUCTO,
                NOMBRE,
                PRECIO_NETO,
                ESTADO
            ) VALUES (
                :codigo,
                :nombre,
                :precio_neto,
                :estado
            )
        """, {
            "codigo": codigo,
            "nombre": nombre,
            "precio_neto": precio_neto,
            "estado": estado,
        })
        conexion.commit()
        print("Producto insertado correctamente")
    except oracledb.DatabaseError as e:
        print(f"Error al insertar: {e}")
        if conexion: conexion.rollback()
    finally:
        if cursor: cursor.close()
        if conexion: conexion.close()










def obtener_productos():
    conexion = None
    cursor = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()  # type: ignore
        cursor.execute("""
            SELECT CODIGO_PRODUCTO, NOMBRE, PRECIO_NETO, ESTADO
            FROM PRODUCTO
            ORDER BY CODIGO_PRODUCTO
        """)
        productos = cursor.fetchall()
        return productos  # ← IMPORTANTE: retornar la lista
    except oracledb.DatabaseError as e:
        print(f"Error al obtener los productos: {e}")
        return []
    finally:
        if cursor: cursor.close()
        if conexion: conexion.close()











def cambiar_precio_producto(codigo, nuevo_precio):
    conexion = None
    cursor = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()  # type: ignore
        cursor.execute("""
            UPDATE PRODUCTO
            SET PRECIO_NETO = :nuevo_precio
            WHERE CODIGO_PRODUCTO = :codigo
        """, {
            "nuevo_precio": nuevo_precio,
            "codigo": codigo
        })
        conexion.commit()
        print("Precio del producto actualizado correctamente")
    except oracledb.DatabaseError as e:
        print(f"Error al actualizar el precio del producto: {e}")
        if conexion: conexion.rollback()
    finally:
        if cursor: cursor.close()
        if conexion: conexion.close()





def eliminar_producto(codigo):
    conexion = None
    cursor = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()  # type: ignore
        cursor.execute("""
            DELETE FROM PRODUCTO
            WHERE CODIGO_PRODUCTO = :codigo
        """, { "codigo": codigo })
        conexion.commit()
        print("Producto eliminado correctamente")
    except oracledb.DatabaseError as e:
        print(f"Error al eliminar el producto: {e}")
        if conexion: conexion.rollback()
    finally:
        if cursor: cursor.close()
        if conexion: conexion.close()


if __name__ == "__main__":
    obtener_productos()