# Mi fondo de armario

Chatbot de sugerencias de ropa (gustos, estilo, subculturas) con LLM (Claude), servidor MCP para base de datos e imágenes. Proyecto formativo.

## Puesta en marcha (Windows, cmd)

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Edita `.env` y añade tu `ANTHROPIC_API_KEY`. Después:

```
python agent\chat_basico.py
```

## Estructura

- `data/` dataset e imágenes
- `db/` esquema y scripts de carga
- `mcp_server/` servidor MCP
- `agent/` lógica del chatbot
- `ui/` interfaz

## Fases

1. [x] Entorno y chat básico
2. [x] Base de datos SQLite (`python db\cargar_catalogo.py`)
3. [ ] Servidor MCP (`python mcp_server\server.py`, pendiente de verificar con el Inspector)
4. [ ] Agente conectado al MCP
5. [ ] Imágenes en la UI
6. [ ] Mejoras (embeddings, memoria)
