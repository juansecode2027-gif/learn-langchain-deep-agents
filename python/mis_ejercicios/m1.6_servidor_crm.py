"""Ejercicio 5, parte A: SERVIDOR MCP con tu tool de CRM.

Este archivo NO se ejecuta a mano: lo enciende m1.6_agente_mcp_crm.py.
Basado en m1/m1.6_dice_server.py, con tu tool buscar_cliente del Ejercicio 4.
"""

from mcp.server.fastmcp import FastMCP

# El servidor: un programa aparte que ofrece tools a quien se conecte.
mcp = FastMCP("crm", log_level="WARNING")

# Los mismos clientes ficticios del Ejercicio 4.
CLIENTES = {
    "ana": {"empresa": "Café Andino", "etapa": "negociación", "valor_usd": 5000},
    "luis": {"empresa": "TecnoSur", "etapa": "primer contacto", "valor_usd": 1200},
    "marta": {"empresa": "Flores del Valle", "etapa": "ganado", "valor_usd": 8000},
}


# Lo único que cambia frente al Ejercicio 4: @tool pasa a ser @mcp.tool()
@mcp.tool()
def buscar_cliente(nombre: str) -> str:
    """Busca un cliente del CRM por su nombre y devuelve su empresa, etapa de venta y valor en dólares. Úsala siempre que pregunten por un cliente."""
    cliente = CLIENTES.get(nombre.lower())
    if cliente is None:
        return f"No existe el cliente {nombre}. Clientes disponibles: {list(CLIENTES)}"
    return str(cliente)


if __name__ == "__main__":
    mcp.run()  # enciende el servidor y espera a que un cliente se conecte
