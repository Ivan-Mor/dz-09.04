import tkinter as ttk

from func1 import create_window1
from func2 import create_window2
from func3 import create_window3
from func4 import create_window4

hello_window = ttk.Tk()
hello_window.geometry("450x450")
hello_window.title("Main function")

functions = ["Функция 1", "Функция 2", "Функция 3", "Функция 4"]


def main():
    choice = var.get()
    match choice:
        case "Функция 1":
            result_label.config(text=f"Идет запуск {choice}, пожалуйста, подождите...")
            create_window1()
        case "Функция 2":
            result_label.config(text=f"Идет запуск {choice}, пожалуйста, подождите...")
            create_window2()
        case "Функция 3":
            result_label.config(text=f"Идет запуск {choice}, пожалуйста, подождите...")
            create_window3()
        case "Функция 4":
            result_label.config(text=f"Идет запуск {choice}, пожалуйста, подождите...")
            create_window4()


var = ttk.StringVar(hello_window, f"{functions[0]}")

for func in functions:
    ttk.Radiobutton(
        hello_window,
        text=func,
        variable=var,
        value=func,
        command=main,
    ).pack(pady=5)

result_label = ttk.Label(hello_window, text="")
result_label.pack(pady=10)

ttk.Button(hello_window, text="Выйти", command=hello_window.destroy).pack(pady=100)
hello_window.mainloop()
