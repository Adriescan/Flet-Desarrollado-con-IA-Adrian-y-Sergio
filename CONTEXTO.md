# CONTEXTO DEL PROYECTO
(Pega este archivo al inicio de cada conversación con la IA)

## 1. Proyecto
- Nombre: Panel de administración de Digimon
- Objetivo: CRUD de digimones con búsqueda y login, con base de datos y ORM
- Fase actual: [Fase 02 - ORM y SQLite en consola]
- Última actualización: [14/12/2026]

## 2. Versiones (OBLIGATORIO RESPETAR)
- Python: [3.14.10]
- Flet: 1.0. Versión instalada (pip show flet): [1.1.2]
- SQLAlchemy: 2.1.9, estilo 2.0 (DeclarativeBase, Mapped, mapped_column, select())
- Base de datos actual: [SQLite: digimon.db]  |  Futuro: MariaDB/MySQL
- Sistema operativo / editor: [Windows 11 / Visual Studio Code]

## 3. PROHIBIDO (sintaxis antigua)
- Flet: ft.app(target=main), ElevatedButton, ft.colors, error_text, page.go, page.open, Dropdown on_change
- SQLAlchemy: declarative_base(), session.query(), sintaxis 1.x
- Si no estás seguro de que algo exista en mi versión, dímelo. No lo inventes.

## 4. Estructura de carpetas
```text
digimon_admin/
├── main.py                 # punto de entrada (configura la página)
├── config.py               # lee la configuración desde .env
├── .env                    # NO se sube a Git (credenciales)
├── .env.example            # plantilla sin datos reales (sí se sube)
├── .gitignore
├── requirements.txt        # versiones fijadas
├── CONTEXTO.md             # contexto para la IA
├── BITACORA.md             # registro del trabajo con IA
├── README.md
├── digimon.db              # base de datos de Digimons (no se sube a Git)
├── app/
│   ├── database.py         # engine y sesiones
│   ├── models.py           # modelos SQLAlchemy
│   ├── repositories/       # acceso a datos (CRUD, búsquedas)
│   ├── components/         # Reusable UI components
│   │   │   ├── [..]
│   │   │   └── [..]
│   ├── services/           # lógica de negocio (login, importación API)
│   │   │   ├── [..]
│   │   │   └── [..]
│   ├── views/              # pantallas de Flet
│   │   │   ├── [..]
│   │   │   └── [..]
├── scripts/                # seed.py, crear_admin.py...
│   │   │   ├── probar_orm.py    # Creación de tablas y prueba de inserción
│   │   │   └── [..]
└── tests/
```

## 5. Modelo de datos
| Tabla | Campos principales | Relaciones |
|---|---|---|
| CONFIGURACION | id (PK), clave (UK), valor | Sin relaciones |
| ROLES | id (PK), nombre (UK) | 1:N con USUARIOS |
| USUARIOS | id (PK), nombre_usuario (UK), password_hash, rol_id (FK) | N:1 con ROLES |
| NIVELES_EVOLUCION | id (PK), nombre (UK) | 1:N con DIGIMONS |
| TIPOS | id (PK), nombre (UK) | 1:N con DIGIMONS |
| DIGIMONS | id (PK), nombre, nivel_evolucion_id (FK), tipo_id (FK), descripcion | N:1 con NIVELES_EVOLUCION y TIPOS; N:M con ATAQUES y consigo misma mediante EVOLUCIONES |
| ATAQUES | id (PK), nombre | N:M con DIGIMONS mediante DIGIMON_ATAQUES |
| DIGIMON_ATAQUES | digimon_id (PK, FK), ataque_id (PK, FK) | N:1 con DIGIMONS y ATAQUES |
| EVOLUCIONES | digimon_origen_id (PK, FK), digimon_destino_id (PK, FK) | N:1 con DIGIMONS tanto en origen como en destino |


## 6. Decisiones tomadas
- [14/12/2026] [Seleccion del modelo de datos para nuestra base de datos] - [Era necesario para la fase 1]
- [fecha] [decisión] - [motivo]

## 7. Convenciones de código
- Nombres en español (dominio) y docstrings en español
- La interfaz (views) NO importa SQLAlchemy: solo usa repositorios
- Una clase por pantalla; componentes reutilizables en app/components
- Credenciales siempre en .env (nunca en el código ni en el chat)

## 8. Estado actual
- Hecho: [Creacion del ORM de Digimone y comprobacion del funcionamiento SQLite en consola]
- Funciona: [SQLite en consola funciona]
- Errores abiertos: [No hay errores]

## 9. Siguiente tarea
- Fase 03: Esqueleto de la interfaz

## 10. Código de referencia
(Pega solo los archivos necesarios para la tarea, completos)
