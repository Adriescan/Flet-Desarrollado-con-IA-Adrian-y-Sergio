"""Modelos ORM de la base de datos de Digimon."""

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
)


class Base(DeclarativeBase):
    """Clase base de todos los modelos ORM."""

    pass


class Configuracion(Base):
    """Almacena los parámetros configurables de la aplicación."""

    __tablename__ = "configuracion"

    id: Mapped[int] = mapped_column(primary_key=True)
    clave: Mapped[str] = mapped_column(String(100), unique=True)
    valor: Mapped[str] = mapped_column(String(255))


class Rol(Base):
    """Representa los roles disponibles para los usuarios."""

    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), unique=True)

    usuarios: Mapped[list["Usuario"]] = relationship(
        back_populates="rol"
    )


class Usuario(Base):
    """Representa una cuenta de usuario de la aplicación."""

    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre_usuario: Mapped[str] = mapped_column(
        String(50), unique=True
    )
    password_hash: Mapped[str] = mapped_column(String(255))
    rol_id: Mapped[int] = mapped_column(ForeignKey("roles.id"))

    rol: Mapped["Rol"] = relationship(
        back_populates="usuarios"
    )


class NivelEvolucion(Base):
    """Representa los niveles evolutivos de los Digimons."""

    __tablename__ = "niveles_evolucion"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), unique=True)

    digimons: Mapped[list["Digimon"]] = relationship(
        back_populates="nivel_evolucion"
    )


class Tipo(Base):
    """Representa los distintos tipos de Digimons."""

    __tablename__ = "tipos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True)

    digimons: Mapped[list["Digimon"]] = relationship(
        back_populates="tipo"
    )


class Digimon(Base):
    """Representa un Digimon y sus relaciones."""

    __tablename__ = "digimons"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))

    nivel_evolucion_id: Mapped[int] = mapped_column(
        ForeignKey("niveles_evolucion.id")
    )

    tipo_id: Mapped[int] = mapped_column(
        ForeignKey("tipos.id")
    )

    descripcion: Mapped[str] = mapped_column(Text)

    # Relaciones N:1.
    nivel_evolucion: Mapped["NivelEvolucion"] = relationship(
        back_populates="digimons"
    )

    tipo: Mapped["Tipo"] = relationship(
        back_populates="digimons"
    )

    # Relación N:M con ataques.
    ataques: Mapped[list["Ataque"]] = relationship(
        secondary="digimon_ataques",
        back_populates="digimons"
    )

    # Relación N:M autorreferencial: evoluciones posteriores.
    evoluciones: Mapped[list["Digimon"]] = relationship(
        secondary="evoluciones",
        primaryjoin="Digimon.id == Evolucion.digimon_origen_id",
        secondaryjoin="Digimon.id == Evolucion.digimon_destino_id",
        back_populates="preevoluciones"
    )

    # Relación inversa: evoluciones anteriores.
    preevoluciones: Mapped[list["Digimon"]] = relationship(
        secondary="evoluciones",
        primaryjoin="Digimon.id == Evolucion.digimon_destino_id",
        secondaryjoin="Digimon.id == Evolucion.digimon_origen_id",
        back_populates="evoluciones"
    )


class Ataque(Base):
    """Representa un ataque que pueden compartir varios Digimons."""

    __tablename__ = "ataques"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))

    digimons: Mapped[list["Digimon"]] = relationship(
        secondary="digimon_ataques",
        back_populates="ataques"
    )


class DigimonAtaque(Base):
    """Tabla intermedia entre Digimons y ataques."""

    __tablename__ = "digimon_ataques"

    digimon_id: Mapped[int] = mapped_column(
        ForeignKey("digimons.id"),
        primary_key=True
    )

    ataque_id: Mapped[int] = mapped_column(
        ForeignKey("ataques.id"),
        primary_key=True
    )


class Evolucion(Base):
    """Tabla intermedia de relaciones evolutivas entre Digimons."""

    __tablename__ = "evoluciones"

    digimon_origen_id: Mapped[int] = mapped_column(
        ForeignKey("digimons.id"),
        primary_key=True
    )

    digimon_destino_id: Mapped[int] = mapped_column(
        ForeignKey("digimons.id"),
        primary_key=True
    )