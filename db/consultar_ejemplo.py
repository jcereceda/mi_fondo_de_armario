"""Consulta de ejemplo: top prendas por afinidad con un estilo.

Uso:
    python db\\consultar_ejemplo.py gorpcore
"""
import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).parent / "armario.db"


def main() -> None:
    estilo = sys.argv[1] if len(sys.argv) > 1 else "gorpcore"
    conn = sqlite3.connect(DB_PATH)
    try:
        filas = conn.execute(
            """
            SELECT p.nombre, p.categoria, p.color, p.precio, pe.afinidad
            FROM prendas p
            JOIN prenda_estilo pe ON pe.prenda_id = p.id
            JOIN estilos e ON e.id = pe.estilo_id
            WHERE e.nombre = ?
            ORDER BY pe.afinidad DESC
            LIMIT 10
            """,
            (estilo,),
        ).fetchall()
    finally:
        conn.close()

    if not filas:
        print(f"Sin resultados para el estilo '{estilo}'.")
        return
    for nombre, categoria, color, precio, afinidad in filas:
        print(f"{afinidad:.2f} | {nombre} ({categoria}, {color}) - {precio:.2f} EUR")


if __name__ == "__main__":
    main()
