import tkinter as tk
from tkinter import ttk, messagebox
import convertor_project


class ConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Universal Converter")
        self.geometry("700x500")
        self.configure(bg="white")  

       
        title = tk.Label(self, text="Universal Converter", font=("Arial", 20, "bold"), bg="white", fg="black")
        title.pack(pady=10)

        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill="both")

       
        self.add_temperature_tab(notebook)
        self.add_weight_tab(notebook)
        self.add_length_tab(notebook)
        self.add_currency_tab(notebook)
        self.add_volume_tab(notebook)
        self.add_area_tab(notebook)
        self.add_history_tab(notebook)

    # ---------------- TEMPERATURE ----------------
    def add_temperature_tab(self, notebook):
        frame = tk.Frame(notebook, bg="white")
        notebook.add(frame, text="Temperature")

        tk.Label(frame, text="Enter Value:", bg="white", fg="black").pack(pady=5)
        entry = tk.Entry(frame)
        entry.pack(pady=5)

        options = [
            ("Celsius → Fahrenheit", convertor_project.Temprature.cal_to_far),
            ("Fahrenheit → Celsius", convertor_project.Temprature.far_to_cal),
            ("Celsius → Kelvin", convertor_project.Temprature.cal_to_kal),
            ("Kelvin → Celsius", convertor_project.Temprature.kal_to_cal),
            ("Fahrenheit → Kelvin", convertor_project.Temprature.far_to_kal),
            ("Kelvin → Fahrenheit", convertor_project.Temprature.kal_to_far),
        ]

        def convert(func):
            try:
                val = float(entry.get())
                result = func(val)
                messagebox.showinfo("Result", str(result))
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")

        for text, func in options:
            b = tk.Button(frame, text=text, command=lambda f=func: convert(f),
                          bg="black", fg="white", width=25)
            b.pack(pady=3)

    # ---------------- WEIGHT ----------------
    def add_weight_tab(self, notebook):
        frame = tk.Frame(notebook, bg="white")
        notebook.add(frame, text="Weight")

        tk.Label(frame, text="Enter Value:", bg="white", fg="black").pack(pady=5)
        entry = tk.Entry(frame)
        entry.pack(pady=5)

        options = [
            ("Kg → Pounds", convertor_project.Weight.kg_to_P),
            ("Pounds → Kg", convertor_project.Weight.P_to_Kg),
            ("Gram → Kg", convertor_project.Weight.G_to_Kg),
            ("Kg → Gram", convertor_project.Weight.Kg_to_G),
            ("Ounce → Gram", convertor_project.Weight.Ou_to_G),
            ("Gram → Ounce", convertor_project.Weight.G_to_Ou),
            ("Ton → Kg", convertor_project.Weight.Tn_to_Kg),
            ("Kg → Ton", convertor_project.Weight.Kg_to_Tn),
        ]

        def convert(func):
            try:
                val = float(entry.get())
                result = func(val)
                messagebox.showinfo("Result", str(result))
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")

        for text, func in options:
            b = tk.Button(frame, text=text, command=lambda f=func: convert(f),
                          bg="black", fg="white", width=25)
            b.pack(pady=3)

    # ---------------- LENGTH ----------------
    def add_length_tab(self, notebook):
        frame = tk.Frame(notebook, bg="white")
        notebook.add(frame, text="Length")

        tk.Label(frame, text="Enter Value:", bg="white", fg="black").pack(pady=5)
        entry = tk.Entry(frame)
        entry.pack(pady=5)

        options = [
            ("Meter → Km", convertor_project.Length.meter_to_kilometer),
            ("Km → Meter", convertor_project.Length.kilometer_to_meter),
            ("Cm → Meter", convertor_project.Length.centimeter_to_meter),
            ("Meter → Cm", convertor_project.Length.meter_to_centimeter),
            ("Inch → Cm", convertor_project.Length.inch_to_centimeter),
            ("Cm → Inch", convertor_project.Length.centimeter_to_inch),
            ("Feet → Meter", convertor_project.Length.foot_to_meter),
            ("Meter → Feet", convertor_project.Length.meter_to_foot),
        ]

        def convert(func):
            try:
                val = float(entry.get())
                result = func(val)
                messagebox.showinfo("Result", str(result))
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")

        for text, func in options:
            b = tk.Button(frame, text=text, command=lambda f=func: convert(f),
                          bg="black", fg="white", width=25)
            b.pack(pady=3)

    # ---------------- CURRENCY ----------------
    def add_currency_tab(self, notebook):
        frame = tk.Frame(notebook, bg="white")
        notebook.add(frame, text="Currency")

        tk.Label(frame, text="Amount:", bg="white", fg="black").pack()
        amount_entry = tk.Entry(frame)
        amount_entry.pack()

        tk.Label(frame, text="From (USD, EUR...):", bg="white", fg="black").pack()
        from_entry = tk.Entry(frame)
        from_entry.pack()

        tk.Label(frame, text="To (USD, EUR...):", bg="white", fg="black").pack()
        to_entry = tk.Entry(frame)
        to_entry.pack()

        def convert_currency():
            try:
                amount = float(amount_entry.get())
                from_cur = from_entry.get().upper()
                to_cur = to_entry.get().upper()
                result = convertor_project.Currency.convert_currency(amount, from_cur, to_cur)
                messagebox.showinfo("Result", str(result))
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")

        tk.Button(frame, text="Convert", command=convert_currency,
                  bg="black", fg="white", width=20).pack(pady=10)

    # ---------------- VOLUME ----------------
    def add_volume_tab(self, notebook):
        frame = tk.Frame(notebook, bg="white")
        notebook.add(frame, text="Volume")

        tk.Label(frame, text="Enter Value:", bg="white", fg="black").pack(pady=5)
        entry = tk.Entry(frame)
        entry.pack(pady=5)

        options = [
            ("Liter → ml", convertor_project.Volume.liter_to_milliliter),
            ("ml → Liter", convertor_project.Volume.milliliter_to_liter),
            ("Liter → Gallon", convertor_project.Volume.liter_to_gallon),
            ("Gallon → Liter", convertor_project.Volume.gallon_to_liter),
        ]

        def convert(func):
            try:
                val = float(entry.get())
                result = func(val)
                messagebox.showinfo("Result", str(result))
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")

        for text, func in options:
            b = tk.Button(frame, text=text, command=lambda f=func: convert(f),
                          bg="black", fg="white", width=25)
            b.pack(pady=3)

    # ---------------- AREA ----------------
    def add_area_tab(self, notebook):
        frame = tk.Frame(notebook, bg="white")
        notebook.add(frame, text="Area")

        tk.Label(frame, text="Enter Value:", bg="white", fg="black").pack(pady=5)
        entry = tk.Entry(frame)
        entry.pack(pady=5)

        options = [
            ("Sq.m → Sq.km", convertor_project.Area.square_meter_to_square_kilometer),
            ("Sq.km → Sq.m", convertor_project.Area.square_kilometer_to_square_meter),
            ("Sq.m → Sq.ft", convertor_project.Area.square_meter_to_square_foot),
            ("Sq.ft → Sq.m", convertor_project.Area.square_foot_to_square_meter),
        ]

        def convert(func):
            try:
                val = float(entry.get())
                result = func(val)
                messagebox.showinfo("Result", str(result))
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")

        for text, func in options:
            b = tk.Button(frame, text=text, command=lambda f=func: convert(f),
                          bg="black", fg="white", width=25)
            b.pack(pady=3)

    # ---------------- HISTORY ----------------
    def add_history_tab(self, notebook):
        frame = tk.Frame(notebook, bg="white")
        notebook.add(frame, text="History")

        history_box = tk.Text(frame, width=80, height=20, bg="white", fg="black")
        history_box.pack()

        def load_history():
            try:
                with open("history.txt", "r") as file:
                    history_box.delete("1.0", tk.END)
                    history_box.insert(tk.END, file.read())
            except FileNotFoundError:
                history_box.insert(tk.END, "No history available.")

        tk.Button(frame, text="Load History", command=load_history,
                  bg="black", fg="white").pack(pady=10)


if __name__ == "__main__":
    app = ConverterApp()
    app.mainloop()
