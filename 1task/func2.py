import math as m
import tkinter as ttk

def create_window2():
    first = ttk.Tk()
    first.geometry("400x400")
    first.title("Fuction 2")

    ttk.Label(first, text="Enter value of x:").pack()
    entry_x = ttk.Entry(first)
    entry_x.pack(pady=10)

    def sec_cal():
        try:
            calc_x = float(entry_x.get())
            res = m.cos(calc_x) + m.sin(calc_x)
            result_label.config(text=f"Значение после вычислений {res}", fg="green")
        except ValueError:
            result_label.config(text="Не валидное", fg="red")


    ttk.Button(first, text="Рассчитать", command=sec_cal).pack()

    result_label = ttk.Label(first, text="")
    result_label.pack(pady=10)

    first.mainloop()


