"""Gestiona el motor y las sesiones de la base de datos."""

from pathlib import Path

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from app.models import Base


# Ruta absoluta al directorio principal del proyecto.
RUTA_PROYECTO = Path(__file__).resolve().parent.parent

# Ruta del archivo de la base de datos.
RUTA_DB = RUTA_PROYECTO / "digimon.db"

# URL de conexión a SQLite.
DATABASE_URL = f"sqlite:///{RUTA_DB.as_posix()}"

# Creación del motor de SQLAlchemy.
engine = create_engine(
    DATABASE_URL,
    echo=True
)


@event.listens_for(engine, "connect")
def activar_claves_foraneas(conexion_dbapi, registro_conexion):
    """Activa la comprobación de claves foráneas en SQLite."""

    cursor = conexion_dbapi.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


# Fábrica de sesiones.
SessionLocal = sessionmaker(bind=engine)


def crear_tablas():
    """Crea las tablas que todavía no existen en la base de datos."""

    Base.metadata.create_all(bind=engine)