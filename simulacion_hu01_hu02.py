"""
Simulación académica de las historias HU-01 y HU-02.
Proyecto: Sistema de Servicios Escolares (UAEM)
Nota: datos en memoria únicamente; no representa un sistema productivo.
"""

def registrar_estudiante(nombre, matricula, carrera, estudiantes):
    """Registra un estudiante si los campos obligatorios son válidos."""
    if not nombre.strip() or not matricula.strip() or not carrera.strip():
        return False, "Todos los campos son obligatorios."

    # Revisión técnica sugerida: verificar la matrícula antes de insertar.
    if any(estudiante["matricula"] == matricula for estudiante in estudiantes):
        return False, "La matrícula ya está registrada."

    estudiantes.append({
        "nombre": nombre.strip(),
        "matricula": matricula.strip(),
        "carrera": carrera.strip()
    })
    return True, "Estudiante registrado correctamente."


def consultar_estudiante(matricula, estudiantes):
    """Busca un estudiante por matrícula y devuelve su registro o None."""
    for estudiante in estudiantes:
        if estudiante["matricula"] == matricula.strip():
            return estudiante
    return None


if __name__ == "__main__":
    registros = []

    resultado, mensaje = registrar_estudiante(
        "Ana López", "20261001", "Ingeniería de Software", registros
    )
    print(mensaje)

    # Prueba de rechazo de matrícula duplicada.
    resultado, mensaje = registrar_estudiante(
        "Ana López", "20261001", "Ingeniería de Software", registros
    )
    print(mensaje)

    encontrado = consultar_estudiante("20261001", registros)
    print("Consulta:", encontrado)
