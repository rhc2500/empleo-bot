from buscador import Buscador
from base_datos import BaseDatos


def obtener_id(url):

    if "/ad/" in url:

        return url.split("/ad/")[1].split("?")[0]

    if "/details/" in url:

        return url.split("/details/")[1].split("?")[0]

    return url


def buscar_ofertas():

    buscador = Buscador()

    db = BaseDatos()

    ofertas = buscador.buscar()

    nuevas = 0

    if not ofertas:

        print("\nNo se encontraron ofertas.")

        db.cerrar()

        return

    for oferta in ofertas:

        id_oferta = obtener_id(oferta["url"])

        if db.es_oferta_nueva(id_oferta):

            nuevas += 1

            print("\n==============================")
            print("🆕 NUEVA OFERTA")
            print("==============================")
            print("Puesto:", oferta["titulo"])
            print("Empresa:", oferta["empresa"])
            print("Ciudad:", oferta["ciudad"])
            print("Enlace:", oferta["url"])

            db.guardar_oferta(

                id_oferta,

                oferta["titulo"],

                oferta["url"]

            )

    if nuevas == 0:

        print("\n✅ No hay ofertas nuevas.")

    else:

        print(f"\n✅ Se encontraron {nuevas} ofertas nuevas.")

    db.cerrar()


def mostrar_menu():

    while True:

        print("\n======================")
        print("🤖 EMPLEOBOT")
        print("======================")
        print("1. Buscar ofertas")
        print("2. Ver configuración")
        print("3. Cambiar ciudad")
        print("4. Cambiar profesión")
        print("5. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":

            buscar_ofertas()

        elif opcion == "2":

            db = BaseDatos()

            print("\n===== CONFIGURACIÓN =====")
            print("Ciudad:", db.obtener_configuracion("ciudad"))
            print("Profesión:", db.obtener_configuracion("profesion"))
            print("Radio:", db.obtener_configuracion("radio"), "km")

            db.cerrar()

        elif opcion == "3":

            db = BaseDatos()

            print("\nCiudad actual:", db.obtener_configuracion("ciudad"))

            ciudad = input("Nueva ciudad: ")

            if ciudad.strip():

                db.guardar_configuracion("ciudad", ciudad)

                print("\n✅ Ciudad actualizada.")

            db.cerrar()

        elif opcion == "4":

            db = BaseDatos()

            print("\n1. Instalador Electrico")
            print("2. Electricista")
            print("3. Mantenimiento")
            print("4. Fotovoltaica")
            print("5. Automatización Industrial")
            print("6. Otra")

            op = input("\nSeleccione: ")

            profesiones = {

                "1": "Instalador Electrico",
                "2": "Electricista",
                "3": "Mantenimiento",
                "4": "Fotovoltaica",
                "5": "Automatización Industrial"

            }

            if op == "6":

                profesion = input("Nueva profesión: ")

            else:

                profesion = profesiones.get(op)

            if profesion:

                db.guardar_configuracion(

                    "profesion",

                    profesion

                )

                print("\n✅ Profesión actualizada.")

            db.cerrar()

        elif opcion == "5":

            print("\nHasta luego 👋")

            break

        else:

            print("\nOpción incorrecta.")