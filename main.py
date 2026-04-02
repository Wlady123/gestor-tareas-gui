import tkinter as tk
from tkinter import messagebox

# ------------------ VENTANA PRINCIPAL ------------------
ventana=tk.Tk()
ventana.title ("Gestor de Tareas PRO")
ventana.geometry("400x500")
ventana.config(bg="#f0f0f0")
# ------------------ LISTA DE TAREAS ------------------
tareas=[]

# ------------------ FUNCIONES ------------------
def actualizar_lista():
    lista_tareas.delete(0,tk.END)
    for i, (tarea,completada) in enumerate (tareas):
        lista_tareas.insert(tk.END,tarea)
        # Feedback visual avanzado
        if completada:
            lista_tareas.itemconfig(i, fg="green") # color verde
        else:
            lista_tareas.itemconfig(i, fg="black")

def agregar_tarea():
    tarea = entrada.get().strip()
    if tarea:
        tareas.append((tarea, False))
        entrada.delete(0,tk.END)
        actualizar_lista()
    else:
        messagebox.showwarning("Advertencia", "Escribe una tarea")

def completar_tarea():
    try:
        indice = lista_tareas.curselection()[0]
        tarea, estado = tareas[indice]
        tareas[indice] = (tarea, not estado) # alterna estado
        actualizar_lista()
    except IndexError:
        messagebox.showwarning ("Advertencia", "Selecciona una tarea")

def eliminar_tarea():
    try:
        indice = lista_tareas.curselection()[0]
        tareas.pop(indice)
        actualizar_lista()
    except IndexError:
        messagebox.showwarning ("Advertencia", "Selecciona una tarea")

# ------------------ INTERFAZ ------------------
# Campo de entrada
entrada = tk.Entry(ventana, width=30, font=("Arial", 12))
entrada.pack(pady=10)
# Frame para lista + scroll
frame_lista = tk.Frame(ventana)
frame_lista.pack(pady=10)

scrollbar = tk.Scrollbar(frame_lista)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

lista_tareas = tk.Listbox(
    frame_lista,
    width=40,
    height=5,
    font=("Arial", 11),
    yscrollcommand=scrollbar.set
)
lista_tareas.pack()

scrollbar.config(command=lista_tareas.yview)

# ------------------ BOTONES ------------------
btn_agregar = tk.Button(ventana, text="Agregar", width=15, command=agregar_tarea)
btn_agregar.pack(pady=5)
btn_completar = tk.Button(ventana, text="Completar", width=15,  command=completar_tarea)
btn_completar.pack(pady=5)
btn_eliminar = tk.Button(ventana, text="Eliminar", width=15, command=eliminar_tarea)
btn_eliminar.pack(pady=5)

# ------------------ ATAJOS DE TECLADO ------------------
ventana.bind("<Return>", lambda event: agregar_tarea())
ventana.bind("<Shift-c>", lambda event: completar_tarea())
ventana.bind("<Shift-d>", lambda event: eliminar_tarea())
ventana.bind("<Delete>", lambda event: eliminar_tarea())
ventana.bind("<Escape>", lambda event: ventana.quit())

# ------------------ EJECUCIÓN ------------------
ventana.mainloop()


