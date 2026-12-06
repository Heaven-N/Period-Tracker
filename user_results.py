"""Display the users results using a calendar."""

import calendar
from datetime import date
import tkinter as tk
from tkinter import ttk


def _as_date(value):
    if isinstance(value, date):
        return value
    if not value:
        return None
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        return None


def build_tab(notebook):
    """Add a color-coded calendar and return its result update function."""
    page = ttk.Frame(notebook, padding=9)
    notebook.add(page, text="Results")

    ttk.Label(page, text="Your cycle calendar", style="Title.TLabel").pack(anchor="w")
    cycle_summary = tk.StringVar(value="Cycle estimate not available yet")
    ttk.Label(
        page, textvariable=cycle_summary, style="Hint.TLabel", wraplength=320
    ).pack(anchor="w", pady=(1, 2))

    month_state = {"year": date.today().year, "month": date.today().month}
    month_title = tk.StringVar()
    month_bar = ttk.Frame(page)
    month_bar.pack(fill="x", pady=(4, 3))
    calendar_grid = ttk.Frame(page)

    recorded_dates = set()
    predicted_date = None
    error_message = tk.StringVar(value="")

    ttk.Button(
        month_bar,
        text="‹",
        width=3,
        command=lambda: change_month(-1),
    ).pack(side="left")
    ttk.Label(
        month_bar,
        textvariable=month_title,
        font=("Arial", 13, "bold"),
        anchor="center",
    ).pack(side="left", fill="x", expand=True)
    ttk.Button(
        month_bar,
        text="›",
        width=3,
        command=lambda: change_month(1),
    ).pack(side="right")

    weekdays = ttk.Frame(page)
    weekdays.pack(fill="x")
    weekday_names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    for column, name in enumerate(weekday_names):
        weekdays.columnconfigure(column, weight=1, uniform="weekday")
        ttk.Label(
            weekdays,
            text=name,
            anchor="center",
            font=("Arial", 8, "bold"),
        ).grid(row=0, column=column, sticky="ew", padx=1, pady=(1, 2))

    calendar_grid.pack(fill="x")
    for column in range(7):
        calendar_grid.columnconfigure(column, weight=1, uniform="day")
    for row in range(6):
        calendar_grid.rowconfigure(row, weight=1, uniform="week")

    day_cells = []
    for row in range(6):
        row_cells = []
        for column in range(7):
            cell = tk.Frame(
                calendar_grid,
                height=27,
                bg="#fbf8fa",
                highlightthickness=1,
                highlightbackground="#e7e0e5",
            )
            cell.grid(row=row, column=column, sticky="nsew", padx=1, pady=1)
            cell.grid_propagate(False)
            label = tk.Label(cell, text="", bg="#fbf8fa", fg="#31233b", font=("Arial", 9))
            label.pack(fill="both", expand=True)
            row_cells.append((cell, label))
        day_cells.append(row_cells)

    legend = ttk.Frame(page)
    legend.pack(fill="x", pady=(4, 5))
    tk.Label(legend, text="●", fg="#c95167", font=("Arial", 12)).pack(side="left")
    ttk.Label(legend, text="Recorded period start").pack(side="left", padx=(2, 10))
    tk.Label(legend, text="●", fg="#3d9c83", font=("Arial", 12)).pack(side="left")
    ttk.Label(legend, text="Estimated next period").pack(side="left", padx=2)

    error_label = ttk.Label(
        page, textvariable=error_message, foreground="#a33333", wraplength=320
    )
    error_label.pack(anchor="w", pady=(0, 3))

    card_area = ttk.Frame(page)
    card_area.pack(fill="x", pady=(2, 5))
    card_area.columnconfigure(0, weight=1, uniform="phase")
    card_area.columnconfigure(1, weight=1, uniform="phase")
    phase_values = {
        "Period": tk.StringVar(value="No starts recorded"),
        "Follicular": tk.StringVar(value="Waiting for calculation"),
        "Ovulation": tk.StringVar(value="Waiting for calculation"),
        "Luteal": tk.StringVar(value="Waiting for calculation"),
    }
    phase_colors = {
        "Period": "#f9dfe3",
        "Follicular": "#f8edce",
        "Ovulation": "#d8f1e8",
        "Luteal": "#ece6fa",
    }
    for index, phase in enumerate(phase_values):
        row, column = divmod(index, 2)
        card = tk.Frame(
            card_area,
            bg=phase_colors[phase],
            padx=7,
            pady=5,
            highlightthickness=1,
            highlightbackground="#e7e0e5",
        )
        card.grid(row=row, column=column, sticky="nsew", padx=2, pady=2)
        tk.Label(
            card, text=phase, bg=phase_colors[phase], fg="#342a45", font=("Arial", 10, "bold")
        ).pack(anchor="w")
        tk.Label(
            card,
            textvariable=phase_values[phase],
            bg=phase_colors[phase],
            fg="#645b72",
            font=("Arial", 8),
            wraplength=135,
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

    next_card = ttk.LabelFrame(page, text="Next period", padding=(8, 5))
    next_card.pack(fill="x")
    next_period_value = tk.StringVar(value="Not calculated yet")
    ttk.Label(
        next_card, textvariable=next_period_value, style="Result.TLabel"
    ).pack(anchor="w")

    def refresh_calendar():
        year = month_state["year"]
        month = month_state["month"]
        month_title.set(f"{calendar.month_name[month]} {year}")
        cal = calendar.Calendar(firstweekday=6)
        weeks = cal.monthdayscalendar(year, month)
        today = date.today()

        for row in range(6):
            for column in range(7):
                cell, label = day_cells[row][column]
                day_number = weeks[row][column] if row < len(weeks) else 0
                background = "#fbf8fa"
                foreground = "#31233b"
                if day_number:
                    marked_date = date(year, month, day_number)
                    if marked_date in recorded_dates:
                        background = "#f3aab6"
                    if marked_date == predicted_date:
                        background = "#a8dfd1"
                    if marked_date == today:
                        cell.configure(highlightbackground="#55416c", highlightthickness=2)
                    else:
                        cell.configure(highlightbackground="#e7e0e5", highlightthickness=1)
                    label.configure(text=str(day_number), bg=background, fg=foreground)
                else:
                    cell.configure(highlightbackground="#fbf8fa", highlightthickness=1)
                    label.configure(text="", bg=background, fg=foreground)
                cell.configure(bg=background)

    def change_month(offset):
        month = month_state["month"] + offset
        year = month_state["year"]
        if month < 1:
            year -= 1
            month = 12
        elif month > 12:
            year += 1
            month = 1
        month_state.update(year=year, month=month)
        refresh_calendar()

    def update_results(
        last_start_date=None,
        cycle_length=None,
        next_period=None,
        error=None,
        period_dates=None,
        phase_summaries=None,
    ):
        nonlocal recorded_dates, predicted_date
        if period_dates is not None:
            recorded_dates = {
                parsed
                for value in period_dates
                if (parsed := _as_date(value)) is not None
            }
        elif last_start_date:
            parsed_last = _as_date(last_start_date)
            if parsed_last:
                recorded_dates.add(parsed_last)

        predicted_date = _as_date(next_period)
        latest_date = max(recorded_dates) if recorded_dates else _as_date(last_start_date)
        latest_text = latest_date.strftime("%b %d, %Y") if latest_date else "Not recorded"
        cycle_text = f"{cycle_length} days" if cycle_length is not None else "Not calculated"
        cycle_summary.set(f"Latest start: {latest_text}   •   Cycle length: {cycle_text}")
        phase_values["Period"].set(
            f"{len(recorded_dates)} start date(s) recorded"
            if recorded_dates
            else "No starts recorded"
        )
        for phase in ("Follicular", "Ovulation", "Luteal"):
            summary = (phase_summaries or {}).get(phase)
            phase_values[phase].set(summary or "Waiting for calculation")

        if next_period:
            next_period_value.set(
                predicted_date.strftime("%B %d, %Y") if predicted_date else str(next_period)
            )
        else:
            next_period_value.set("Not calculated yet")
        error_message.set(error or "")
        refresh_calendar()

    refresh_calendar()
    return page, update_results
