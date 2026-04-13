import math as m
import tkinter as ttk

def create_window1():
    first = ttk.Tk()
    first.geometry("400x400")
    first.title("Function 1")
    ttk.Label(first, text="Enter value of a:").pack()
    entry_a = ttk.Entry(first)
    entry_a.pack(pady=10)

    ttk.Label(first, text="Enter value of b:").pack()
    entry_b = ttk.Entry(first)
    entry_b.pack(pady=10)

    result_label = ttk.Label(first, text="")
    result_label.pack(pady=10)

    def first_cal():
        try:
            calc_a = float(entry_a.get())
            calc_b = float(entry_b.get())
            res = (
                calc_a**2 / 3
                + (calc_a**2 + 4) / calc_b
                + m.sqrt(calc_a**2 + 4) / 4
                + m.sqrt((calc_a**2 + 4) ** 3) / 4
            )
            result_label.config(text=f"Значение после вычислений {res}", fg="green")
        except ZeroDivisionError:
            result_label.config(text="Нельзя делить на 0", fg="red")
        except ValueError:
            result_label.config(text="Не валидное", fg="red")

    ttk.Button(first, text="Рассчитать", command=first_cal).pack()

    first.mainloop()






