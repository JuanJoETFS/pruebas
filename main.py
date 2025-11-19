# main.py

from src.gestor_tareas import GestorTareas

def mostrar_menu():
    print("\n--- Gestor de Tareas ---")
    print("1. Agregar tarea")
    print("2. Listar tareas")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")

def main():
    gestor = GestorTareas()

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            desc = input("Descripción de la tarea: ")
            gestor.agregar_tarea(desc)
            print("✅ Tarea agregada")

        elif opcion == "2":
            print("\n📋 Lista de tareas:")
            for i, t in enumerate(gestor.listar_tareas()):
                estado = "✔" if t["completada"] else "✘"
                print(f"{i}. {t['descripcion']} [{estado}]")

        elif opcion == "3":
            idx = int(input("Índice de tarea a completar: "))
            if gestor.completar_tarea(idx):
                print("✔ Tarea completada")
            else:
                print("❌ Índice inválido")

        elif opcion == "4":
            idx = int(input("Índice de tarea a eliminar: "))
            if gestor.eliminar_tarea(idx):
                print("🗑 Tarea eliminada")
            else:
                print("❌ Índice inválido")

        elif opcion == "5":
            print("¡Hasta luego!")
            break

        else:
            print("❌ Opción no válida")

if __name__ == "__main__":
    main()
