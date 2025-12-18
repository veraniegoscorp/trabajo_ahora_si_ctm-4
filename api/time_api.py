import requests
from datetime import datetime

def obtener_fecha_api():
    url = "https://timeapi.io/api/Time/current/zone"
    params = {"timeZone": "America/Santiago"}

    try:
        r = requests.get(url, params=params, timeout=5)
        r.raise_for_status()  # revienta si hay error HTTP

        data = r.json()

        # timeapi.io a veces cambia, así que mejor ser flexibles
        if "date" in data:
            return data["date"]  # yyyy-mm-dd
        elif "dateTime" in data:
            return data["dateTime"].split("T")[0]
        else:
            raise ValueError("Formato de fecha desconocido")

    except Exception as e:
        print("Error con la API, usando fecha local:", e)
        return obtener_fecha_actual()


def obtener_fecha_actual():
    return datetime.now().strftime("%Y-%m-%d")


if __name__ == "__main__":
    print("Fecha obtenida de la API:", obtener_fecha_api())
    print("Fecha local:", obtener_fecha_actual())