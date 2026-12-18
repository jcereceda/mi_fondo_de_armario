"""Crea db/armario.db a partir de schema.sql y carga un catalogo inicial.

Uso (desde la raiz del proyecto, con el entorno virtual activo):
    python db\\cargar_catalogo.py

Es idempotente: borra y recrea las tablas en cada ejecucion.
Solo usa la libreria estandar (sqlite3).
"""
import sqlite3
from pathlib import Path

BASE = Path(__file__).parent
DB_PATH = BASE / "armario.db"
SCHEMA_PATH = BASE / "schema.sql"

ESTILOS = {
    "gorpcore": "Ropa outdoor y de montana llevada en la ciudad: chaquetas tecnicas, forros polares, colores tierra y vivos, calzado de trekking.",
    "skater": "Estilo de skate de los 90 y actual: prendas holgadas, zapatillas planas resistentes, graficos y gorras.",
    "goth": "Estetica oscura y romantica: negro dominante, cuero, encaje, botas robustas, plata y silueta dramatica.",
    "y2k": "Moda de finales de los 90 y principios de los 2000: brillos, tiro bajo, colores pastel y metalicos, siluetas ajustadas y cortas.",
    "preppy": "Estilo universitario clasico: polos, camisas oxford, punto, chinos, mocasines y colores sobrios.",
    "punk": "Actitud rebelde: cuero, tachuelas, tartan, vaqueros rotos, botas militares y camisetas de bandas.",
    "streetwear": "Ropa urbana de inspiracion hip hop y cultura sneaker: sudaderas oversize, zapatillas llamativas y logos.",
    "minimalista": "Lineas limpias, paleta neutra, cortes sencillos y buena calidad de tejido, sin logos ni estampados.",
    "vintage": "Piezas de inspiracion retro de los 70 a los 90: pana, denim lavado, estampados y cortes clasicos.",
    "techwear": "Funcional y futurista: tejidos tecnicos, bolsillos, cremalleras, siluetas anchas y colores oscuros.",
}

# (nombre, categoria, color, temporada, precio, {estilo: afinidad})
PRENDAS = [
    ("Chaqueta shell impermeable", "chaqueta", "naranja", "entretiempo", 129.0, {"gorpcore": 0.95, "techwear": 0.6, "streetwear": 0.4}),
    ("Forro polar sherpa", "sudadera", "beige", "invierno", 69.0, {"gorpcore": 0.9, "vintage": 0.5, "minimalista": 0.3}),
    ("Pantalon cargo tecnico", "pantalon", "verde oliva", "todo el ano", 79.0, {"gorpcore": 0.8, "techwear": 0.8, "skater": 0.4}),
    ("Botas de trekking", "calzado", "marron", "todo el ano", 139.0, {"gorpcore": 0.95, "punk": 0.3}),
    ("Chaleco acolchado", "chaqueta", "azul marino", "invierno", 89.0, {"gorpcore": 0.8, "preppy": 0.5}),
    ("Gorra de nylon 5 paneles", "accesorio", "gris", "todo el ano", 25.0, {"gorpcore": 0.7, "skater": 0.6, "streetwear": 0.5}),
    ("Riñonera tecnica", "accesorio", "negro", "todo el ano", 35.0, {"techwear": 0.9, "gorpcore": 0.7, "streetwear": 0.5}),
    ("Camiseta grafica skate", "camiseta", "negro", "verano", 29.0, {"skater": 0.95, "streetwear": 0.6, "punk": 0.4}),
    ("Pantalon baggy de skate", "pantalon", "azul denim", "todo el ano", 59.0, {"skater": 0.95, "streetwear": 0.6, "vintage": 0.4}),
    ("Zapatillas skate suela vulcanizada", "calzado", "blanco", "todo el ano", 75.0, {"skater": 0.95, "streetwear": 0.5}),
    ("Sudadera con capucha oversize", "sudadera", "gris jaspeado", "invierno", 55.0, {"skater": 0.8, "streetwear": 0.9, "minimalista": 0.3}),
    ("Camisa de franela a cuadros", "camisa", "rojo y negro", "entretiempo", 45.0, {"skater": 0.8, "punk": 0.5, "vintage": 0.6, "gorpcore": 0.4}),
    ("Beanie de punto", "accesorio", "negro", "invierno", 18.0, {"skater": 0.8, "goth": 0.4, "punk": 0.5, "streetwear": 0.6}),
    ("Camiseta de manga larga con encaje", "camiseta", "negro", "entretiempo", 38.0, {"goth": 0.9, "y2k": 0.3}),
    ("Chaqueta de cuero biker", "chaqueta", "negro", "entretiempo", 189.0, {"punk": 0.9, "goth": 0.8, "vintage": 0.5}),
    ("Botas de plataforma", "calzado", "negro", "todo el ano", 119.0, {"goth": 0.95, "punk": 0.7, "y2k": 0.4}),
    ("Falda larga de tul", "falda", "negro", "todo el ano", 49.0, {"goth": 0.95}),
    ("Pantalon pitillo de cuero sintetico", "pantalon", "negro", "todo el ano", 65.0, {"goth": 0.8, "punk": 0.7, "y2k": 0.3}),
    ("Gargantilla de plata con cruz", "accesorio", "plata", "todo el ano", 22.0, {"goth": 0.95, "punk": 0.5, "y2k": 0.4}),
    ("Top corto con brillos", "camiseta", "plateado", "verano", 24.0, {"y2k": 0.95}),
    ("Vaqueros de tiro bajo", "pantalon", "azul claro", "todo el ano", 59.0, {"y2k": 0.95, "vintage": 0.4}),
    ("Minifalda plisada", "falda", "rosa pastel", "verano", 32.0, {"y2k": 0.9, "preppy": 0.5}),
    ("Bolso baguette", "accesorio", "rosa", "todo el ano", 45.0, {"y2k": 0.9, "vintage": 0.3}),
    ("Cardigan corto de punto", "chaqueta", "lila", "entretiempo", 42.0, {"y2k": 0.8, "preppy": 0.4, "vintage": 0.3}),
    ("Polo de piqué", "camiseta", "azul marino", "verano", 49.0, {"preppy": 0.95, "minimalista": 0.4}),
    ("Camisa oxford", "camisa", "azul claro", "todo el ano", 59.0, {"preppy": 0.95, "minimalista": 0.6}),
    ("Chinos beige", "pantalon", "beige", "todo el ano", 65.0, {"preppy": 0.9, "minimalista": 0.6}),
    ("Jersey de lana con cuello pico", "sudadera", "verde botella", "invierno", 79.0, {"preppy": 0.9, "vintage": 0.5, "minimalista": 0.4}),
    ("Mocasines de cuero", "calzado", "marron", "todo el ano", 99.0, {"preppy": 0.95, "vintage": 0.4}),
    ("Camiseta de banda estampada", "camiseta", "negro", "todo el ano", 27.0, {"punk": 0.95, "goth": 0.4, "skater": 0.4}),
    ("Pantalon de tartan con cadenas", "pantalon", "rojo y negro", "todo el ano", 69.0, {"punk": 0.95, "goth": 0.4}),
    ("Botas militares", "calzado", "negro", "todo el ano", 109.0, {"punk": 0.9, "goth": 0.7, "gorpcore": 0.3}),
    ("Cinturon de tachuelas", "accesorio", "negro", "todo el ano", 20.0, {"punk": 0.95, "goth": 0.5}),
    ("Zapatillas chunky de edicion limitada", "calzado", "blanco y rojo", "todo el ano", 149.0, {"streetwear": 0.95, "y2k": 0.4}),
    ("Chandal de tres rayas", "pantalon", "negro", "todo el ano", 70.0, {"streetwear": 0.8, "vintage": 0.5, "y2k": 0.4}),
    ("Chaqueta bomber", "chaqueta", "verde militar", "entretiempo", 95.0, {"streetwear": 0.85, "punk": 0.4, "vintage": 0.4}),
    ("Camiseta lisa de algodon grueso", "camiseta", "blanco", "todo el ano", 25.0, {"minimalista": 0.95, "preppy": 0.3}),
    ("Pantalon recto de lana", "pantalon", "gris", "todo el ano", 89.0, {"minimalista": 0.9, "preppy": 0.5}),
    ("Abrigo largo estructurado", "chaqueta", "camel", "invierno", 179.0, {"minimalista": 0.9, "preppy": 0.4}),
    ("Zapatillas de cuero blanco liso", "calzado", "blanco", "todo el ano", 95.0, {"minimalista": 0.95, "preppy": 0.4, "streetwear": 0.3}),
    ("Chaqueta vaquera lavada", "chaqueta", "azul denim", "entretiempo", 79.0, {"vintage": 0.9, "skater": 0.4, "punk": 0.3}),
    ("Pantalon de pana acampanado", "pantalon", "marron", "invierno", 69.0, {"vintage": 0.95}),
    ("Camisa de estampado retro", "camisa", "naranja y marron", "verano", 49.0, {"vintage": 0.95}),
    ("Chaqueta tecnica con cremalleras", "chaqueta", "negro", "todo el ano", 169.0, {"techwear": 0.95, "gorpcore": 0.6}),
    ("Pantalon jogger con bolsillos", "pantalon", "negro", "todo el ano", 85.0, {"techwear": 0.9, "streetwear": 0.5}),
    ("Mochila impermeable roll-top", "accesorio", "negro", "todo el ano", 89.0, {"techwear": 0.85, "gorpcore": 0.8}),
]


def main() -> None:
    DB_PATH.unlink(missing_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.execute("PRAGMA foreign_keys = ON")

        estilo_ids = {}
        for nombre, descripcion in ESTILOS.items():
            cur = conn.execute(
                "INSERT INTO estilos (nombre, descripcion) VALUES (?, ?)",
                (nombre, descripcion),
            )
            estilo_ids[nombre] = cur.lastrowid

        n_relaciones = 0
        for nombre, categoria, color, temporada, precio, afinidades in PRENDAS:
            cur = conn.execute(
                "INSERT INTO prendas (nombre, categoria, color, temporada, precio, imagen_path) "
                "VALUES (?, ?, ?, ?, ?, NULL)",
                (nombre, categoria, color, temporada, precio),
            )
            for estilo, afinidad in afinidades.items():
                conn.execute(
                    "INSERT INTO prenda_estilo (prenda_id, estilo_id, afinidad) VALUES (?, ?, ?)",
                    (cur.lastrowid, estilo_ids[estilo], afinidad),
                )
                n_relaciones += 1

        conn.commit()
        print(f"Base de datos creada en {DB_PATH}")
        print(f"  estilos: {len(ESTILOS)} | prendas: {len(PRENDAS)} | relaciones: {n_relaciones}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
