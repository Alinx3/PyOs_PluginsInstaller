import tkinter as Tk
import calendar
import datetime

def init(register, storage):
    def GenCalendar():
        """ Vista de calendario del mes actual """

        print("Abriendo calendario...")

        # Obtener fecha actual
        hoy = datetime.date.today()
        year = hoy.year
        month = hoy.month

        # Crear ventana
        root = Tk.Tk()
        root.title("Calendario")
        root.geometry("400x300")

        # Generar calendario del mes actual
        cal = calendar.TextCalendar(firstweekday=0)
        mes_texto = cal.formatmonth(year, month)

        # Mostrar calendario
        label = Tk.Label(root, text=mes_texto, font=("Consolas", 12), justify="left")
        label.pack(padx=20, pady=20)

        root.mainloop()
    def Hora():
        """Abrir reloj"""
        print("🕒 Abriendo reloj...")

        root = Tk.Tk()
        root.title("Reloj")
        root.geometry("300x150")

        label = Tk.Label(root, font=("Consolas", 30), fg="green")
        label.pack(expand=True)

        def actualizar():
            ahora = datetime.datetime.now().strftime("%H:%M:%S")  # Hora actual
            label.config(text=ahora)
            root.after(1000, actualizar)  # Actualiza cada 1 segundo

        actualizar()
        root.mainloop()



    register("Clock", Hora)
    register("Calend", GenCalendar)
