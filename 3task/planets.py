import tkinter as ttk
from math import pi

debt_w = ttk.Tk()
debt_w.geometry("400x400")
debt_w.title("Кредитование")


def debt_calc():
    try:
       Radius_1 = float(entry_R1.get())
       Speed_1 = float(entry_v1.get())
       Radius_2 = float(entry_R2.get())
       Speed_2 = float(entry_v2.get())
       Lenght_of_year_1 = 2 * Radius_1 * pi / Speed_1
       Lenght_of_year_2 = 2 * Radius_2 * pi / Speed_2
       if Lenght_of_year_1 > Lenght_of_year_2:
           result_label.config(text=f"Длина года на 1 планете: {Lenght_of_year_1:.2f}\n"
                                f"на 2 планете: {Lenght_of_year_2:.2f}\n"
                                 "Длина года на 1 планете больше", fg="green")
       elif Lenght_of_year_1 < Lenght_of_year_2:
           result_label.config(text=f"Длина года на 1 планете: {Lenght_of_year_1:.2f}\n"
                               f"на 2 планете: {Lenght_of_year_2:.2f}\n"
                               "Длина года на 2 планете больше", fg="green")
       else:
        result_label.config(text=f"Длина года на 1 планете: {Lenght_of_year_1:.2f}\n"
                f"на 2 планете: {Lenght_of_year_2:.2f}\n"
                "Длина года одинакова", fg="green")

    except ValueError:
        result_label.config(text="Не валидное значение!", fg="red")

ttk.Label(debt_w, text="Планета номер 1").pack()

ttk.Label(debt_w, text="Введите орбитальную скорость 1 планеты:").pack()
entry_v1 = ttk.Entry(debt_w)
entry_v1.pack(pady=8)

ttk.Label(debt_w, text="Введите радиус орбиты 1 планеты:").pack()
entry_R1 = ttk.Entry(debt_w)
entry_R1.pack(pady=8)

ttk.Label(debt_w, text="Планета номер 2").pack()

ttk.Label(debt_w, text="Введите орбитальную скорость 1 планеты:").pack()
entry_v2 = ttk.Entry(debt_w)
entry_v2.pack(pady=8)

ttk.Label(debt_w, text="Введите радиус орбиты 1 планеты:").pack()
entry_R2 = ttk.Entry(debt_w)
entry_R2.pack(pady=8)

ttk.Button(debt_w, text="Рассчитать длину года", command=debt_calc).pack(pady=15)


result_label = ttk.Label(debt_w, text="")
result_label.pack(pady=10)

debt_w.mainloop()
