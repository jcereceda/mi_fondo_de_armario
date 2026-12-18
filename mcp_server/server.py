"""Servidor MCP de solo lectura sobre db/armario.db.

Tools expuestas:
    - listar_estilos
    - buscar_prendas
    - prendas_por_estilo
    - obtener_prenda

Ejecución (stdio):
    python mcp_server\\server.py

Importante: con transporte stdio NO se puede escribir con print() en stdout,
porque corrompe el protocolo. Para depurar usa stderr o logging.
"""
import sqlite3
from pathlib import Path

from mcp.server.fastmcp import FastMCP

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "armario.db"
MAX_RESULTADOS = 20

mcp = FastMCP("mifondodearmario")


def _conectar() -> sqlite3.Connection:
    """Abre la base de datos en modo solo lectura."""
    if not DB_PATH.exists():
        raise FileNotFoundError(
            "No existe db/armario.db. Ejecuta: python db\\cargar_catalogo.py"
        )
    conn = sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def _limitar(limite: int) -> int:
    return max(1, min(limite, MAX_RESULTADOS))


@mcp.tool()
def listar_estilos() -> list[dict]:
    """Lista los estilos y subculturas disponibles con su descripción."""
    conn = _conectar()
    try:
        filas = conn.execute(
            "SELECT id, nombre, descripcion FROM estilos ORDER BY nombre"
        ).fetchall()
    finally:
        conn.close()
    return [dict(f) for f in filas]


@mcp.tool()
def buscar_prendas(
    categoria: str | None = None,
    color: str | None = None,
    temporada: str | None = None,
    precio_max: float | None = None,
    limite: int = 10,
) -> list[dict]:
    """Busca prendas por filtros opcionales.

    Args:
        categoria: p. ej. camiseta, sudadera, pantalon, chaqueta, calzado.
        color: texto parcial, p. ej. negro.
        temporada: verano, invierno, entretiempo o todo el año.
        precio_max: precio máximo en euros.
        limite: número máximo de resultados (1-20).
    """
    condiciones: list[str] = []
    parametros: list = []
    if categoria:
        condiciones.append("LOWER(categoria) = LOWER(?)")
        parametros.append(categoria)
    if color:
        condiciones.append("LOWER(color) LIKE LOWER(?)")
        parametros.append(f"%{color}%")
    if temporada:
        condiciones.append("LOWER(temporada) = LOWER(?)")
        parametros.append(temporada)
    if precio_max is not None:
        condiciones.append("precio <= ?")
        parametros.append(precio_max)

    where = f"WHERE {' AND '.join(condiciones)}" if condiciones else ""
    parametros.append(_limitar(limite))

    conn = _conectar()
    try:
        filas = conn.execute(
            "SELECT id, nombre, categoria, color, temporada, precio, "
            f"imagen_path FROM prendas {where} ORDER BY precio LIMIT ?",
            parametros,
        ).fetchall()
    finally:
        conn.close()
    return [dict(f) for f in filas]


@mcp.tool()
def prendas_por_estilo(
    estilo: str,
    categoria: str | None = None,
    limite: int = 10,
) -> list[dict]:
    """Devuelve las prendas con más afinidad a un estilo o subcultura.

    Args:
        estilo: nombre exacto del estilo (usa listar_estilos para verlos).
        categoria: filtro opcional por categoría.
        limite: número máximo de resultados (1-20).
    """
    sql = (
        "SELECT p.id, p.nombre, p.categoria, p.color, p.temporada, "
        "p.precio, p.imagen_path, pe.afinidad "
        "FROM prendas p "
        "JOIN prenda_estilo pe ON pe.prenda_id = p.id "
        "JOIN estilos e ON e.id = pe.estilo_id "
        "WHERE LOWER(e.nombre) = LOWER(?)"
    )
    parametros: list = [estilo]
    if categoria:
        sql += " AND LOWER(p.categoria) = LOWER(?)"
        parametros.append(categoria)
    sql += " ORDER BY pe.afinidad DESC LIMIT ?"
    parametros.append(_limitar(limite))

    conn = _conectar()
    try:
        filas = conn.execute(sql, parametros).fetchall()
    finally:
        conn.close()
    return [dict(f) for f in filas]


@mcp.tool()
def obtener_prenda(prenda_id: int) -> dict:
    """Devuelve el detalle de una prenda y sus afinidades por estilo."""
    conn = _conectar()
    try:
        prenda = conn.execute(
            "SELECT id, nombre, categoria, color, temporada, precio, "
            "imagen_path FROM prendas WHERE id = ?",
            (prenda_id,),
        ).fetchone()
        if prenda is None:
            return {"error": f"No existe la prenda con id {prenda_id}"}
        estilos = conn.execute(
            "SELECT e.nombre AS estilo, pe.afinidad "
            "FROM prenda_estilo pe JOIN estilos e ON e.id = pe.estilo_id "
            "WHERE pe.prenda_id = ? ORDER BY pe.afinidad DESC",
            (prenda_id,),
        ).fetchall()
    finally:
        conn.close()
    detalle = dict(prenda)
    detalle["estilos"] = [dict(e) for e in estilos]
    return detalle


if __name__ == "__main__":
    mcp.run()
