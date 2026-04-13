import tkinter as ttk

debt_w = ttk.Tk()
debt_w.geometry("400x400")
debt_w.title("Кредитование")


def debt_calc():
    try:
        val_i = float(entry_i.get())
        val_s = float(entry_s.get())
        val_n = int(entry_n.get())
        p = val_i / 1200
        if val_n <= 0:
            result_label.config(text="Кол-во месяцев не может быть <=0!", fg="red")
        elif val_s <= 0:
            result_label.config(text="Сумма займа не может быть <=0!", fg="red")
        elif val_i == 0:
            m = val_s / val_n
            result_label.config(
                text=f"Ваша ежемесячная выплата составит примерно {m} рублей\n"
            )
        else:
            m = val_s * p * (1 + p) ** val_n / ((1 + p) ** val_n - 1)
            total_sum_to_pay = m * val_n
            overpayment = total_sum_to_pay - val_s
            result_label.config(
                text=f"Ваша ежемесячная выплата составит примерно: {m:.2f}р.\n"
                f"Общая сумма к выплате: {total_sum_to_pay:.2f}р.\n"
                f"Переплата составит {overpayment:.2f}р.", fg='green'
            )
    except ValueError:
        result_label.config(text="Не валидное значение!", fg="red")


ttk.Label(debt_w, text="Введите годовую процентную ставку(i):").pack()
entry_i = ttk.Entry(debt_w)
entry_i.pack(pady=8)

ttk.Label(debt_w, text="Введите сумму займа(s):").pack()
entry_s = ttk.Entry(debt_w)
entry_s.pack(pady=8)

ttk.Label(debt_w, text="Введите количество месяцев на которые взят кредит(n):").pack()
entry_n = ttk.Entry(debt_w)
entry_n.pack(pady=8)

ttk.Button(debt_w, text="Рассчитать кредит", command=debt_calc).pack(pady=15)


result_label = ttk.Label(debt_w, text="")
result_label.pack(pady=10)

debt_w.mainloop()
