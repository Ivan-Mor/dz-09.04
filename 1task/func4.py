import math as m
import tkinter as ttk

def create_window4():
    first = ttk.Tk()
    first.geometry("400x400")
    first.title("Function 4")

    ttk.Label(first, text="Enter value of x:").pack()
    entry_x = ttk.Entry(first)
    entry_x.pack(pady=10)


    def fourth_cal():
        try:
            calc_x = float(entry_x.get())
            res = 5 * calc_x + 3 * calc_x ** 2 * m.sqrt(1+m.sin(calc_x)**2)
            result_label.config(text=f"Значение после вычислений {res}", fg="green")
        except ValueError:
            result_label.config(text="Не валидное", fg="red")


    ttk.Button(first, text="Рассчитать", command=fourth_cal).pack()

    result_label = ttk.Label(first, text="")
    result_label.pack(pady=10)

    first.mainloop()
