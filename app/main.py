# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import usuarios, productos, pedidos, pagos, boletas

# ==========================================================
# 🌸 Inicialización de la aplicación principal
# ==========================================================
app = FastAPI(
    title="🌸 Flor y Vida API",
    description="Backend oficial de Flor y Vida — Maneja usuarios, productos, pedidos y pagos.",
    version="1.0.0"
)

# ==========================================================
# 🔓 Configuración de CORS (permite conexión desde el Frontend)
# ==========================================================
# Si tu frontend está en localhost o en otro dominio, agrégalo aquí:
origins = [
    "http://127.0.0.1:5500",   # Live Server de VSCode
    "http://localhost:5500",   # Otra versión local
    "http://127.0.0.1:8000",   # Por si pruebas API en docs
    "http://localhost"         # General
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,         # Permitir peticiones desde el Frontend
    allow_credentials=True,
    allow_methods=["*"],           # Permitir todos los métodos (GET, POST, PUT, DELETE)
    allow_headers=["*"],           # Permitir todos los encabezados
)

# ==========================================================
# 🔗 Registro de routers (modulares)
# ==========================================================
app.include_router(usuarios.router)
app.include_router(productos.router)
app.include_router(pedidos.router)
app.include_router(pagos.router)
app.include_router(boletas.router)

# ==========================================================
# 🏁 Ruta raíz
# ==========================================================
@app.get("/")
def root():
    """
    Ruta base de prueba para verificar que el backend funcione.
    """
    return {"mensaje": "🌸 Bienvenida al backend de Flor y Vida 💐",
            "version": "1.0.0",
            "autor": "Equipo Flor y Vida"}

