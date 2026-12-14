"""Comprueba las operaciones CRUD y las consultas del ORM."""

from sqlalchemy import select

from app.database import SessionLocal, crear_tablas
from app.models import (
    Configuracion,
    Rol,
    Usuario,
    NivelEvolucion,
    Tipo,
    Digimon,
    Ataque,
    DigimonAtaque,
    Evolucion,
)


def insertar_datos():
    """Inserta datos de ejemplo en las nueve tablas."""

    with SessionLocal() as session:

        configuracion_existente = session.scalar(
            select(Configuracion).where(
                Configuracion.clave == "prueba_orm_realizada"
            )
        )

        if configuracion_existente is not None:
            print("Los datos de prueba ya están insertados.")
            return

        configuracion = Configuracion(
            clave="max_usuarios",
            valor="100"
        )

        rol = Rol(nombre="usuario")

        usuario = Usuario(
            nombre_usuario="usuario_prueba",
            password_hash="HASH_FICTICIO_NO_VALIDO",
            rol=rol
        )

        nivel_rookie = NivelEvolucion(nombre="Rookie")
        nivel_champion = NivelEvolucion(nombre="Champion")

        tipo = Tipo(nombre="Reptil")

        agumon = Digimon(
            nombre="Agumon",
            nivel_evolucion=nivel_rookie,
            tipo=tipo,
            descripcion="Digimon de aspecto reptiliano."
        )

        greymon = Digimon(
            nombre="Greymon",
            nivel_evolucion=nivel_champion,
            tipo=tipo,
            descripcion="Digimon de gran tamaño."
        )

        ataque = Ataque(nombre="Pepper Breath")

        agumon.ataques.append(ataque)
        agumon.evoluciones.append(greymon)

        marca_prueba = Configuracion(
            clave="prueba_orm_realizada",
            valor="true"
        )

        session.add_all([
            configuracion,
            rol,
            usuario,
            nivel_rookie,
            nivel_champion,
            tipo,
            agumon,
            greymon,
            ataque,
            marca_prueba
        ])

        session.commit()

        print("\nDatos de prueba insertados correctamente.")


def consultar_datos():
    """Comprueba el número de registros y las relaciones."""

    with SessionLocal() as session:

        print("\n--- COMPROBACIÓN DE TABLAS ---")

        modelos = [
            Configuracion,
            Rol,
            Usuario,
            NivelEvolucion,
            Tipo,
            Digimon,
            Ataque,
            DigimonAtaque,
            Evolucion
        ]

        for modelo in modelos:
            registros = session.scalars(
                select(modelo)
            ).all()

            print(
                f"{modelo.__tablename__}: "
                f"{len(registros)} registro(s)"
            )

        print("\n--- USUARIOS ---")

        usuarios = session.scalars(
            select(Usuario)
        ).all()

        for usuario in usuarios:
            print(
                f"Usuario: {usuario.nombre_usuario} | "
                f"Rol: {usuario.rol.nombre}"
            )

        print("\n--- DIGIMONS ---")

        digimons = session.scalars(
            select(Digimon)
        ).all()

        for digimon in digimons:
            print(f"\nNombre: {digimon.nombre}")
            print(f"Nivel: {digimon.nivel_evolucion.nombre}")
            print(f"Tipo: {digimon.tipo.nombre}")
            print(f"Descripción: {digimon.descripcion}")

            print(
                "Ataques:",
                ", ".join(
                    ataque.nombre
                    for ataque in digimon.ataques
                ) or "Ninguno"
            )

            print(
                "Evoluciones:",
                ", ".join(
                    evolucion.nombre
                    for evolucion in digimon.evoluciones
                ) or "Ninguna"
            )

            print(
                "Preevoluciones:",
                ", ".join(
                    preevolucion.nombre
                    for preevolucion in digimon.preevoluciones
                ) or "Ninguna"
            )


def listar_registros():
    """Lista los registros de todas las tablas."""

    print("\n--- LISTAR TODOS LOS REGISTROS ---")

    with SessionLocal() as session:

        modelos = [
            Configuracion,
            Rol,
            Usuario,
            NivelEvolucion,
            Tipo,
            Digimon,
            Ataque,
            DigimonAtaque,
            Evolucion
        ]

        for modelo in modelos:

            print(f"\nTabla: {modelo.__tablename__}")

            registros = session.scalars(
                select(modelo)
            ).all()

            for registro in registros:

                datos = {
                    columna.name: getattr(registro, columna.name)
                    for columna in modelo.__table__.columns
                    if columna.name != "password_hash"
                }

                print(datos)


def buscar_por_nombre(nombre):
    """Busca Digimons cuyo nombre contiene el texto indicado."""

    print(f"\n--- BUSCAR POR NOMBRE: {nombre} ---")

    with SessionLocal() as session:

        consulta = select(Digimon).where(
            Digimon.nombre.ilike(f"%{nombre}%")
        )

        digimons = session.scalars(consulta).all()

        if not digimons:
            print("No se encontraron Digimons.")

        for digimon in digimons:
            print(f"ID: {digimon.id} | Nombre: {digimon.nombre}")


def filtrar_por_nivel(nivel):
    """Filtra Digimons por nivel evolutivo mediante un JOIN."""

    print(f"\n--- FILTRAR POR NIVEL: {nivel} ---")

    with SessionLocal() as session:

        consulta = (
            select(Digimon)
            .join(Digimon.nivel_evolucion)
            .where(NivelEvolucion.nombre == nivel)
        )

        digimons = session.scalars(consulta).all()

        if not digimons:
            print("No se encontraron Digimons.")

        for digimon in digimons:
            print(f"ID: {digimon.id} | Nombre: {digimon.nombre}")


def crear_digimon_temporal():
    """Crea un Digimon temporal para probar UPDATE y DELETE."""

    print("\n--- CREAR DIGIMON TEMPORAL ---")

    with SessionLocal() as session:

        nivel = session.scalar(
            select(NivelEvolucion).where(
                NivelEvolucion.nombre == "Rookie"
            )
        )

        tipo = session.scalar(
            select(Tipo).where(
                Tipo.nombre == "Reptil"
            )
        )

        if nivel is None or tipo is None:
            raise RuntimeError(
                "No existen el nivel o el tipo necesarios."
            )

        digimon = Digimon(
            nombre="Digimon de prueba",
            nivel_evolucion=nivel,
            tipo=tipo,
            descripcion="Registro temporal para probar el CRUD."
        )

        session.add(digimon)

        # Ejecuta el INSERT y obtiene el ID generado.
        session.flush()

        digimon_id = digimon.id

        session.commit()

        print(f"Digimon temporal creado con ID: {digimon_id}")

        return digimon_id


def actualizar_digimon(digimon_id, nuevo_nombre, nueva_descripcion):
    """Actualiza el nombre y la descripción de un Digimon."""

    print(f"\n--- ACTUALIZAR DIGIMON ID: {digimon_id} ---")

    with SessionLocal() as session:

        digimon = session.get(Digimon, digimon_id)

        if digimon is None:
            print("El Digimon no existe.")
            return

        digimon.nombre = nuevo_nombre
        digimon.descripcion = nueva_descripcion

        session.commit()

        print(f"Digimon actualizado: {nuevo_nombre}")


def borrar_digimon(digimon_id):
    """Elimina un Digimon mediante su clave primaria."""

    print(f"\n--- BORRAR DIGIMON ID: {digimon_id} ---")

    with SessionLocal() as session:

        digimon = session.get(Digimon, digimon_id)

        if digimon is None:
            print("El Digimon no existe.")
            return

        session.delete(digimon)
        session.commit()

        print("Digimon eliminado correctamente.")


def main():
    """Ejecuta todas las pruebas de consultas y operaciones CRUD."""

    crear_tablas()
    insertar_datos()
    consultar_datos()

    # Pruebas de consulta.
    listar_registros()
    buscar_por_nombre("mon")
    filtrar_por_nivel("Rookie")

    # Pruebas de creación, actualización y eliminación.
    digimon_id = crear_digimon_temporal()

    actualizar_digimon(
        digimon_id,
        "Digimon modificado",
        "Descripción actualizada mediante SQLAlchemy."
    )

    # Comprobar que se ha actualizado correctamente.
    buscar_por_nombre("Digimon modificado")

    borrar_digimon(digimon_id)

    # Comprobar que se ha eliminado correctamente.
    buscar_por_nombre("Digimon modificado")

    print("\n--- PRUEBAS FINALIZADAS ---")


if __name__ == "__main__":
    main()