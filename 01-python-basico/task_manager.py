import json
import os
from datetime import datetime

TASKS_FILE = 'tasks.json'

def load_tasks() -> list:
    """Carga las tareas desde el archivo JSON si existe."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r', encoding='utf-8') as file:
        return json.load(file)

def save_tasks(tasks: list):
    """Guarda la lista de tareas en el archivo JSON."""
    with open(TASKS_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)

def add_task(description: str):
    """Añade una nueva tarea con la fecha actual."""
    tasks = load_tasks()
    new_task = {
        'id': len(tasks) + 1,
        'description': description,
        'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'completed': False
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"✅ Tarea añadida: '{description}'")

def view_tasks():
    """Muestra todas las tareas."""
    tasks = load_tasks()
    if not tasks:
        print("📭 No hay tareas pendientes.")
        return

    print("\n=== Lista de Tareas ===")
    for task in tasks:
        status = "✅" if task['completed'] else "❌"
        print(f"[{task['id']}] {status} | {task['date']} | {task['description']}")
    print("=======================\n")

def complete_task(task_id: int):
    """Marca una tarea como completada por su ID."""
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            save_tasks(tasks)
            print(f"🎉 Tarea {task_id} marcada como completada.")
            return
    print(f"⚠️ No se encontró la tarea con ID {task_id}.")

def main():
    while True:
        print("\n1. Ver tareas\n2. Añadir tarea\n3. Completar tarea\n4. Salir")
        choice = input("Elige una opción: ")

        if choice == '1':
            view_tasks()
        elif choice == '2':
            desc = input("Descripción de la tarea: ")
            if desc.strip():
                add_task(desc)
        elif choice == '3':
            try:
                t_id = int(input("ID de la tarea a completar: "))
                complete_task(t_id)
            except ValueError:
                print("Por favor, ingresa un número válido.")
        elif choice == '4':
            print("Saliendo del gestor...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()