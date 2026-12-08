import calendar
from datetime import date
import tkinter as tk
from tkinter import ttk


def build_tab(notebook, on_calculate=None):
    """Collect the values required by predict_nextPeriod and invoke its callback."""
    page = ttk.Frame(notebook, padding=16)
    notebook.add(page, text="Period tracking")

    ttk.Label(page, text="Period tracking", style="Title.TLabel").pack(anchor="w")
    ttk.Label(
        page,
        text="Enter the most recent period start date and your cycle length. The calculation will estimate the next start date.",
        wraplength=320,
    ).pack(anchor="w", pady=(5, 14))

    today = date.today()
    months = list(calendar.month_name)[1:]
    years = [str(year) for year in range(today.year - 10, today.year + 1)]
    month_var = tk.StringVar()
    day_var = tk.StringVar()
    year_var = tk.StringVar()

    date_fields = ttk.Frame(page)
    date_fields.pack(fill="x", pady=(0, 14))
    month_frame = ttk.Frame(date_fields)
    day_frame = ttk.Frame(date_fields)
    year_frame = ttk.Frame(date_fields)
    month_frame.pack(fill="x", pady=(0, 6))
    day_frame.pack(fill="x", pady=(0, 6))
    year_frame.pack(fill="x")

    ttk.Label(month_frame, text="Start month").pack(anchor="w")
    month_box = ttk.Combobox(
        month_frame, textvariable=month_var, values=months, state="readonly"
    )
    month_box.pack(fill="x")
    ttk.Label(day_frame, text="Start day").pack(anchor="w")
    day_box = ttk.Combobox(day_frame, textvariable=day_var, state="readonly")
    day_box.pack(fill="x")
    ttk.Label(year_frame, text="Start year").pack(anchor="w")
    year_box = ttk.Combobox(
        year_frame, textvariable=year_var, values=years, state="readonly"
    )
    year_box.pack(fill="x")

    cycle_length_var = tk.StringVar()
    ttk.Label(page, text="Cycle length (days)").pack(anchor="w")
    ttk.Entry(page, textvariable=cycle_length_var).pack(fill="x", pady=(3, 12))

    message = tk.StringVar(value="")
    ttk.Label(page, textvariable=message, wraplength=320).pack(anchor="w", pady=(0, 8))

    def refresh_days(_event=None):
        if not month_var.get() or not year_var.get():
            day_box.configure(values=[])
            day_var.set("")
            return
        month = months.index(month_var.get()) + 1
        number_of_days = calendar.monthrange(int(year_var.get()), month)[1]
        previous_day = day_var.get()
        choices = [str(day) for day in range(1, number_of_days + 1)]
        day_box.configure(values=choices)
        day_var.set(previous_day if previous_day in choices else "")

    month_box.bind("<<ComboboxSelected>>", refresh_days)
    year_box.bind("<<ComboboxSelected>>", refresh_days)

    def calculate():
        if not (month_var.get() and day_var.get() and year_var.get()):
            message.set("Choose a start month, day, and year.")
            return
        if on_calculate is None:
            message.set("The period calculator is not connected yet.")
            return
        month = months.index(month_var.get()) + 1
        start_date = f"{int(year_var.get()):04d}-{month:02d}-{int(day_var.get()):02d}"
        on_calculate(start_date, cycle_length_var.get().strip())

    ttk.Button(page, text="Calculate next period", command=calculate).pack(anchor="w")

    def set_message(text):
        message.set(text)

    page.set_message = set_message
    return page
