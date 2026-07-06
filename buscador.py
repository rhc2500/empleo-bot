import requests

from config import ADZUNA_APP_ID, ADZUNA_APP_KEY, KEYWORDS
from base_datos import BaseDatos


class Buscador:

    def buscar(self):

        # Leer configuración desde la base de datos
        db = BaseDatos()

        ciudad = db.obtener_configuracion("ciudad")
        profesion = db.obtener_configuracion("profesion")
        radio = db.obtener_configuracion("radio")

        db.cerrar()

        # API de Adzuna
        url = "https://api.adzuna.com/v1/api/jobs/es/search/1"

        params = {
            "app_id": ADZUNA_APP_ID,
            "app_key": ADZUNA_APP_KEY,
            "what": profesion,
            "where": ciudad,
            "distance": radio,
            "content-type": "application/json"
        }

        try:

            response = requests.get(url, params=params)

            if response.status_code != 200:
                print(f"Error en la API de Adzuna: {response.status_code}")
                print(response.text)
                return []

            data = response.json()

            resultados = data.get("results", [])

            ofertas = []

            for job in resultados:

                titulo = (job.get("title") or "")
                titulo = titulo.replace("<strong>", "").replace("</strong>", "")

                titulo_minusculas = titulo.lower()

                if any(palabra in titulo_minusculas for palabra in KEYWORDS):

                    ofertas.append({
                        "titulo": titulo,
                        "empresa": job.get("company", {}).get("display_name", "Empresa no especificada"),
                        "ciudad": job.get("location", {}).get("display_name", ciudad),
                        "url": job.get("redirect_url")
                    })

            return ofertas

        except Exception as e:
            print(f"Error al conectar con el buscador: {e}")
            return []