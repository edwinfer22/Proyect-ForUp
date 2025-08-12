import tkinter as tk

def on_click():
    label.config(text="¡Hola, mundo!")

app = tk.Tk()
app.title("Mi Primera App")

label = tk.Label(app, text="Presiona el botón")
label.pack(pady=10)

button = tk.Button(app, text="Haz clic aquí", command=on_click)
button.pack(pady=10)

app.mainloop()