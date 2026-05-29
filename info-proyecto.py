
# info-proyecto.py
# Completa este archivo con los datos reales de tu proyecto
# Ejecutalo con: python info-proyecto.py

# ── DATOS DEL PROYECTO ──────────────────────────────────────
nombre_proyecto = "repositorio"        # escribe el nombre de tu proyecto
descripcion = "Una pagina enfocads en hacer tours en la cuidad de medellin"            # que problema resuelve
tecnologias = ["MySQL","React"]            # ["React", "Django", "MySQL"]
integrantes = ["Helen Henao","Yulisa Henao"]            # ["Nombre1", "Nombre2", "Nombre3"]
funcionalidades = [         # lista las funcionalidades principales
    "Login de usuarios",
    "CRUD del usuario ",
    "lugares destacados"
    "lugares historias"
]
estado = "En construccion"                 # "En construccion", "Beta", "Terminado"

# ── TAREAS DEL EQUIPO ────────────────────────────────────────
tareas_completadas = [
     "Diseno de base de datos",
     "Prototipo de interfaz",
     "login del usuario",
     "CRUD"
]
tareas_pendientes = [
    "pago por pse",
    " algunas validacion en registro",
    "reservas"
    "chat bot para contactarnos"
]
tareas_en_progreso = [
    "Diseno de pantallas principales",
]

# ── FUNCIONES ────────────────────────────────────────────────
def mostrar_info():
    print("=" * 45)
    print(f"  PROYECTO: {nombre_proyecto}")
    print("=" * 45)
    print(f"  Descripcion : {descripcion}")
    print(f"  Estado      : {estado}")
    print(f"  Tecnologias : {', '.join(tecnologias)}")
    print(f"  Integrantes : {', '.join(integrantes)}")

def mostrar_funcionalidades():
    print("\n  FUNCIONALIDADES:")
    for i, f in enumerate(funcionalidades, 1):
        print(f"    {i}. {f}")

def mostrar_tareas():
    print("\n  TAREAS COMPLETADAS:")
    for t in tareas_completadas:
        print(f"    [x] {t}")
    print("\n  EN PROGRESO:")
    for t in tareas_en_progreso:
        print(f"    [~] {t}")
    print("\n  PENDIENTES:")
    for t in tareas_pendientes:
        print(f"    [ ] {t}")
    total = len(tareas_completadas) + len(tareas_pendientes) + len(tareas_en_progreso)
    print(f"\n  Total tareas: {total} | Completadas: {len(tareas_completadas)}")

# ── EJECUTAR ─────────────────────────────────────────────────
mostrar_info()
mostrar_funcionalidades()
mostrar_tareas()
print("\n" + "=" * 45)