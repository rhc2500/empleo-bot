import sqlite3


class BaseDatos:

    def __init__(self):

        self.conn = sqlite3.connect("empleos.db")
        self.cursor = self.conn.cursor()

        self.crear_tablas()
        self.inicializar_configuracion()

    def crear_tablas(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS ofertas_enviadas (

                id_oferta TEXT PRIMARY KEY,
                titulo TEXT,
                url TEXT,
                fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP

            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS configuracion (

                clave TEXT PRIMARY KEY,
                valor TEXT

            )
        """)

        self.conn.commit()

    # -----------------------------
    # OFERTAS
    # -----------------------------

    def es_oferta_nueva(self, id_oferta):

        self.cursor.execute(

            "SELECT 1 FROM ofertas_enviadas WHERE id_oferta=?",

            (id_oferta,)
        )

        return self.cursor.fetchone() is None

    def guardar_oferta(self, id_oferta, titulo, url):

        try:

            self.cursor.execute("""

                INSERT INTO ofertas_enviadas
                (id_oferta,titulo,url)

                VALUES(?,?,?)

            """,

            (id_oferta, titulo, url))

            self.conn.commit()

        except sqlite3.IntegrityError:

            pass

    # -----------------------------
    # CONFIGURACIÓN
    # -----------------------------

    def guardar_configuracion(self, clave, valor):

        self.cursor.execute("""

            INSERT OR REPLACE INTO configuracion

            VALUES(?,?)

        """,

        (clave, valor))

        self.conn.commit()

    def obtener_configuracion(self, clave, defecto=""):

        self.cursor.execute(

            "SELECT valor FROM configuracion WHERE clave=?",

            (clave,)
        )

        fila = self.cursor.fetchone()

        if fila:

            return fila[0]

        return defecto

    def inicializar_configuracion(self):

        datos = {

            "ciudad": "Elche/Elx, Alicante",
            "profesion": "Electricista",
            "radio": "20"

        }

        for clave, valor in datos.items():

            if self.obtener_configuracion(clave) == "":

                self.guardar_configuracion(clave, valor)

    def cerrar(self):

        self.conn.close()