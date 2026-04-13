import math as m
import tkinter as ttk

def create_window3():
    first = ttk.Tk()
    first.geometry("400x400")
    first.title("Function 3")

    ttk.Label(first, text="Enter value of x:").pack()
    entry_x = ttk.Entry(first)
    entry_x.pack(pady=10)


    def third_cal():
        try:
            calc_x = float(entry_x.get())
            res = (m.cos(calc_x**2) ** 2 + m.sin(2 * calc_x - 1) ** 2) ** (1 / 3)
            result_label.config(text=f"Значение после вычислений {res}", fg="green")
        except ValueError:
            result_label.config(text="Не валидное", fg="red")


    ttk.Button(first, text="Рассчитать", command=third_cal).pack()

    result_label = ttk.Label(first, text="")
    result_label.pack(pady=10)

    first.mainloop()
