import oracledb
from .conexion_oracle import obtener_conexion

def insertar_carrito(id_cliente, subtotal=0.0, descuento_aplicado=0.0, total=0.0):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT seq_carrito.NEXTVAL FROM DUAL")
        id_carrito = cursor.fetchone()[0]
        cursor.execute("""
            INSERT INTO CARRITO (
              ID_CARRITO, ID_CLIENTE, FECHA_CREACION, SUBTOTAL, DESCUENTO_APLICADO, TOTAL
            ) VALUES (
              :id_carrito, :id_cliente, SYSDATE, :subtotal, :descuento_aplicado, :total
            )
        """, {
            "id_carrito": id_carrito,
            "id_cliente": id_cliente,
            "subtotal": subtotal,
            "descuento_aplicado": descuento_aplicado,
            "total": total
        })
        conexion.commit()
        print(f"Carrito creado con éxito → ID: {id_carrito}")
        return id_carrito
    except oracledb.DatabaseError as e:
        print(f"Error al insertar carrito: {e}")
        conexion.rollback()
        return None
    finally:
        cursor.close()
        conexion.close()




        

def obtener_carritos():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("SELECT * FROM CARRITO")
        carritos = cursor.fetchall()
        for I in carritos:
            print(I)

    except oracledb.DatabaseError as e:
        print(f"Error en la consulta: {e}")
        return None

    finally:
        cursor.close()
        conexion.close()









def actualizar_totales(id_carrito, subtotal, descuento_aplicado, total):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("""
            UPDATE CARRITO
            SET SUBTOTAL = :subtotal,
                DESCUENTO_APLICADO = :descuento_aplicado,
                TOTAL = :total
            WHERE ID_CARRITO = :id_carrito
        """, {
            "subtotal": subtotal,
            "descuento_aplicado": descuento_aplicado,
            "total": total,
            "id_carrito": id_carrito
        })
        conexion.commit()
        print("Totales del carrito actualizados correctamente.")
        return True
    except oracledb.DatabaseError as e:
        print(f"Error al actualizar totales del carrito: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()









def eliminar_carrito(id_carrito):
    conexion= obtener_conexion()
    cursor= conexion.cursor()
    try:
        cursor.execute("""
            delete from carrito
            where id_carrito= :id_carrito
        """, {
            "id_carrito": id_carrito
        })
        conexion.commit()
        print("Carrito eliminado correctamente.")
    except oracledb.DatabaseError as e:
        print(f"Error al eliminar el carrito: {e}")

    finally:
        cursor.close()
        conexion.close()