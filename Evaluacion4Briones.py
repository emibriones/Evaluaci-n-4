def mostrar_menu():
    """Muestra las opciones del menú en pantalla."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    """Lee y valida la opción ingresada por el usuario."""
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: Ingrese un número válido entre 1 y 6.")
        except ValueError:
            print("Error: Debe ingresar un número entero.")

# --- FUNCIONES DE VALIDACIÓN (Opción 1) ---

def validar_nombre(nombre):
    """Retorna True si el nombre no está vacío ni es solo espacios."""
    return bool(nombre.strip())

def validar_edad(edad_str):
    """Retorna True si la edad es un número entero mayor que cero."""
    try:
        edad = int(edad_str)
        return edad > 0
    except ValueError:
        return False

def validar_nota(nota_str):
    """Retorna True si la nota es un decimal entre 1.0 y 7.0 inclusive."""
    try:
        nota = float(nota_str)
        return 1.0 <= nota <= 7.0
    except ValueError:
        return False

# --- FUNCIONES DE OPERACIÓN ---

def agregar_estudiante(estudiantes):
    """Solicita, valida y agrega un nuevo estudiante a la colección."""
    nombre = input("Ingrese el nombre completo del estudiante: ")
    edad_str = input("Ingrese la edad del estudiante: ")
    nota_str = input("Ingrese la nota de la asignatura (1.0 - 7.0): ")

    # Llamadas a funciones de validación independientes
    es_nombre_valido = validar_nombre(nombre)
    es_edad_valida = validar_edad(edad_str)
    es_nota_valida = validar_nota(nota_str)

    # Mostrar mensajes de error en la función principal de agregado
    if not es_nombre_valido:
        print("Error: El nombre no puede estar vacío ni contener solo espacios en blanco.")
    if not es_edad_valida:
        print("Error: La edad debe ser un número entero mayor que cero.")
    if not es_nota_valida:
        print("Error: La nota debe ser un número decimal entre 1.0 y 7.0.")

    # Guardado del registro solo si todo es válido
    if es_nombre_valido and es_edad_valida and es_nota_valida:
        nuevo_estudiante = {
            "nombre": nombre.strip(),
            "edad": int(edad_str),
            "nota": float(nota_str),
            "aprobado": False
        }
        estudiantes.append(nuevo_estudiante)
        print(f"¡El estudiante '{nuevo_estudiante['nombre']}' fue agregado con éxito!")
    else:
        print("Operación cancelada: El estudiante no fue registrado debido a errores de formato.")

def buscar_estudiante(estudiantes, nombre):
    """
    Busca un estudiante por coincidencia exacta de nombre. 
    Retorna su posición (índice) o -1 si no existe.
    """
    nombre_buscado = nombre.strip()
    for i, estudiante in enumerate(estudiantes):
        if estudiante["nombre"] == nombre_buscado:
            return i
    return -1

def actualizar_estados(estudiantes):
    """Actualiza el campo 'aprobado' a True (>=4.0) o False (<4.0) para todos."""
    for estudiante in estudiantes:
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False

# --- PROGRAMA PRINCIPAL ---

def main():
    # Colección principal de estudiantes (lista vacía al inicio)
    estudiantes = []
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            agregar_estudiante(estudiantes)
            
        elif opcion == 2:
            nombre = input("Ingrese el nombre del estudiante que desea buscar: ")
            posicion = buscar_estudiante(estudiantes, nombre)
            
            # Es el programa principal quien procesa el retorno de la búsqueda
            if posicion != -1:
                est = estudiantes[posicion]
                print(f"\nEstudiante encontrado en la posición {posicion}:")
                print(f"Nombre: {est['nombre']} | Edad: {est['edad']} | Nota: {est['nota']}")
            else:
                print(f"El estudiante '{nombre}' no se encuentra registrado.")
                
        elif opcion == 3:
            nombre = input("Ingrese el nombre del estudiante que desea eliminar: ")
            posicion = buscar_estudiante(estudiantes, nombre)
            
            if posicion != -1:
                del estudiantes[posicion]
                print(f"El registro de '{nombre}' fue eliminado correctamente.")
            else:
                print(f"El estudiante '{nombre}' no se encuentra registrado.")
                
        elif opcion == 4:
            actualizar_estados(estudiantes)
            print("Se han actualizado los estados de todos los estudiantes correctamente.")
            
        elif opcion == 5:
            # 1. Llamar a la actualización de estado antes de mostrar
            actualizar_estados(estudiantes)
            
            # 2. Mostrar con el formato exacto requerido
            print("\n=== LISTA DE ESTUDIANTES ===")
            if not estudiantes:
                print("La colección está vacía actualmente.")
            else:
                for est in estudiantes:
                    estado_str = "APROBADO" if est["aprobado"] else "REPROBADO"
                    print(f"Nombre: {est['nombre']}")
                    print(f"Edad: {est['edad']}")
                    print(f"Nota: {est['nota']}")
                    print(f"Estado: {estado_str}")
                    print("********************************************")
                    
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break  # Detiene el ciclo del menú de forma limpia

# Punto de entrada del programa
if __name__ == "__main__":
    main()