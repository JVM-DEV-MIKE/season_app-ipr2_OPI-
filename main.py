"""
Графический интерфейс: определение времени года по дате.
Запуск: python main.py
"""

import tkinter as tk
from tkinter import messagebox

from season_logic import (
    get_season,
    parse_date,
    SeasonAppError,
    InvalidInputError,
    InvalidDateError,
)


class SeasonApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Определение времени года")
        self.root.geometry("380x280")
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        # Заголовок
        tk.Label(
            self.root,
            text="Определение времени года по дате",
            font=("Segoe UI", 12, "bold"),
        ).pack(pady=(15, 10))

        # Поля ввода
        frame = tk.Frame(self.root)
        frame.pack(pady=5)

        tk.Label(frame, text="День:", width=8, anchor="e").grid(row=0, column=0, pady=3)
        self.entry_day = tk.Entry(frame, width=10)
        self.entry_day.grid(row=0, column=1, pady=3)

        tk.Label(frame, text="Месяц:", width=8, anchor="e").grid(row=1, column=0, pady=3)
        self.entry_month = tk.Entry(frame, width=10)
        self.entry_month.grid(row=1, column=1, pady=3)

        tk.Label(frame, text="Год:", width=8, anchor="e").grid(row=2, column=0, pady=3)
        self.entry_year = tk.Entry(frame, width=10)
        self.entry_year.grid(row=2, column=1, pady=3)

        # Кнопка
        tk.Button(
            self.root,
            text="Определить время года",
            width=25,
            command=self.on_calculate,
        ).pack(pady=10)

        # Результат
        self.result_label = tk.Label(
            self.root,
            text="",
            font=("Segoe UI", 11),
            fg="#0a6e2a",
        )
        self.result_label.pack(pady=5)

        # Привязка Enter к кнопке (удобство)
        self.root.bind("<Return>", lambda e: self.on_calculate())

    def on_calculate(self):
        """Обработчик нажатия кнопки. Ловит все наши исключения."""
        self.result_label.config(text="")  # сброс прошлого результата

        try:
            day, month, year = parse_date(
                self.entry_day.get(),
                self.entry_month.get(),
                self.entry_year.get(),
            )
            season = get_season(day, month, year)
            self.result_label.config(
                text=f"Время года: {season}",
                fg="#0a6e2a",
            )

        except InvalidInputError as e:
            messagebox.showerror("Ошибка ввода", str(e))
        except InvalidDateError as e:
            messagebox.showerror("Некорректная дата", str(e))
        except SeasonAppError as e:
            # на случай будущих наследников — общий перехват
            messagebox.showerror("Ошибка", str(e))
        except Exception as e:
            # страховка: непредвиденная ошибка, чтобы программа не падала
            messagebox.showerror("Непредвиденная ошибка", str(e))


def main():
    root = tk.Tk()
    app = SeasonApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()