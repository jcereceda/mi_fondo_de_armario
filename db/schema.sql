PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS prenda_estilo;
DROP TABLE IF EXISTS prendas;
DROP TABLE IF EXISTS estilos;

CREATE TABLE estilos (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre      TEXT NOT NULL UNIQUE,
    descripcion TEXT NOT NULL
);

CREATE TABLE prendas (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre      TEXT NOT NULL,
    categoria   TEXT NOT NULL,   -- camiseta, sudadera, pantalon, chaqueta, calzado, accesorio...
    color       TEXT NOT NULL,
    temporada   TEXT NOT NULL,   -- verano, invierno, entretiempo, todo el año
    precio      REAL NOT NULL CHECK (precio >= 0),
    imagen_path TEXT             -- ruta relativa a data/images/ (puede ser NULL de momento)
);

CREATE TABLE prenda_estilo (
    prenda_id INTEGER NOT NULL REFERENCES prendas(id) ON DELETE CASCADE,
    estilo_id INTEGER NOT NULL REFERENCES estilos(id) ON DELETE CASCADE,
    afinidad  REAL NOT NULL CHECK (afinidad BETWEEN 0 AND 1),
    PRIMARY KEY (prenda_id, estilo_id)
);

CREATE INDEX idx_prendas_categoria ON prendas(categoria);
CREATE INDEX idx_prenda_estilo_estilo ON prenda_estilo(estilo_id);
