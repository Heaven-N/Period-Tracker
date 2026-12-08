"""Display the users results using a calendar."""

import calendar
from datetime import date
import tkinter as tk
from tkinter import ttk

# Simple display assumptions; these are not calculated by the period logic.
DEFAULT_BLEED_DAYS = 5
OVULATION_WINDOW_DAYS = 3
ASSUMED_LUTEAL_DAYS = 14


def _as_date(value):
    # The calculator may pass either a date object or an ISO date string.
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
    page = ttk.Frame(notebook)
    notebook.add(page, text="Results")

    # Keep the screen usable in the compact app window; scroll vertically
    # instead of requiring the user to enlarge the whole application.
    canvas = tk.Canvas(page, highlightthickness=0)
    scrollbar = tk.Scrollbar(page, orient="vertical", command=canvas.yview, width=14)
    content = ttk.Frame(canvas, padding=9)
    content.bind(
        "<Configure>",
        lambda _event: canvas.configure(scrollregion=canvas.bbox("all")),
    )
    content_window = canvas.create_window((0, 0), window=content, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfigure(content_window, width=event.width),
    )
    # Pack the scrollbar first so the expanding canvas cannot take its space.
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    ttk.Label(content, text="Your cycle calendar", style="Title.TLabel").pack(anchor="w")
    cycle_summary = tk.StringVar(value="Cycle estimate not available yet")
    cycle_summary_label = ttk.Label(
        content, textvariable=cycle_summary, style="Hint.TLabel", wraplength=320
    )
    cycle_summary_label.pack(anchor="w", pady=(1, 2))

    month_state = {"year": date.today().year, "month": date.today().month}
    month_title = tk.StringVar()
    month_bar = ttk.Frame(content)
    month_bar.pack(fill="x", pady=(4, 3))
    calendar_grid = ttk.Frame(content)

    recorded_dates = set()
    predicted_date = None
    cycle_start = None
    cycle_length_days = None
    phase_by_day = {}
    error_message = tk.StringVar(value="")
    phase_colors = {
        "Period": "#f3aab6",
        "Follicular": "#f0d777",
        "Ovulation": "#a8dfd1",
        "Luteal": "#c7b9ea",
        "Next period": "#3d9c83",
    }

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

    weekdays = ttk.Frame(content)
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

    legend = ttk.Frame(content)
    legend.pack(fill="x", pady=(3, 5))
    for column in range(3):
        legend.columnconfigure(column, weight=1)
    for index, phase in enumerate(("Period", "Follicular", "Ovulation", "Luteal", "Next period")):
        item = ttk.Frame(legend)
        item.grid(row=index // 3, column=index % 3, sticky="w", padx=(0, 3))
        tk.Label(item, text="  ", bg=phase_colors[phase]).pack(side="left")
        ttk.Label(
            item,
            text=phase if phase != "Next period" else "Next",
            font=("Arial", 7),
        ).pack(side="left", padx=(2, 0))

    error_label = ttk.Label(
        content, textvariable=error_message, foreground="#a33333", wraplength=320
    )
    error_label.pack(anchor="w", pady=(0, 3))

    card_area = ttk.Frame(content)
    card_area.pack(fill="x", pady=(2, 5))
    card_area.columnconfigure(0, weight=1, uniform="phase")
    card_area.columnconfigure(1, weight=1, uniform="phase")
    phase_values = {
        "Period": tk.StringVar(value="No starts recorded"),
        "Follicular": tk.StringVar(value="Waiting for calculation"),
        "Ovulation": tk.StringVar(value="Waiting for calculation"),
        "Luteal": tk.StringVar(value="Waiting for calculation"),
    }
    # Keep the phase summary in two columns, matching the reference layout.
    for index, phase in enumerate(phase_values):
        row, column = divmod(index, 2)
        card = tk.Frame(
            card_area,
            bg=phase_colors[phase],
            padx=5,
            pady=4,
            highlightthickness=1,
            highlightbackground="#e7e0e5",
        )
        card.grid(row=row, column=column, sticky="nsew", padx=2, pady=2)
        tk.Label(
            card, text=phase, bg=phase_colors[phase], fg="#342a45", font=("Arial", 9, "bold")
        ).pack(anchor="w")
        tk.Label(
            card,
            textvariable=phase_values[phase],
            bg=phase_colors[phase],
            fg="#645b72",
            font=("Arial", 7),
            wraplength=120,
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

    next_card = ttk.LabelFrame(content, text="Next period", padding=(8, 5))
    next_card.pack(fill="x")
    next_period_value = tk.StringVar(value="Not calculated yet")
    ttk.Label(
        next_card, textvariable=next_period_value, style="Result.TLabel"
    ).pack(anchor="w")
    countdown_value = tk.StringVar(value="")
    ttk.Label(next_card, textvariable=countdown_value, style="Hint.TLabel").pack(
        anchor="w", pady=(2, 0)
    )
    estimate_note = ttk.Label(
        content,
        text="Simplified estimate: 5 bleeding days, a 3-day ovulation window, and 14 luteal days. Bleeding overlaps the follicular phase biologically.",
        style="Hint.TLabel",
        wraplength=320,
        font=("Arial", 7),
    )
    estimate_note.pack(anchor="w", pady=(3, 0))

    def resize_calendar_content(event):
        # Wrap long status text to the actual viewport width, including on HiDPI displays.
        wrap_width = max(150, event.width - 28)
        cycle_summary_label.configure(wraplength=wrap_width)
        error_label.configure(wraplength=wrap_width)
        estimate_note.configure(wraplength=wrap_width)

    canvas.bind("<Configure>", resize_calendar_content, add="+")

    def refresh_calendar():
        # Keep a six-row, Sunday-first grid so each weekday stays in its column.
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
                    if cycle_start and cycle_length_days:
                        cycle_day = (marked_date - cycle_start).days + 1
                        phase = phase_by_day.get(cycle_day)
                        if phase:
                            background = phase_colors[phase]
                    if marked_date in recorded_dates:
                        background = phase_colors["Period"]
                    if marked_date == predicted_date:
                        background = phase_colors["Next period"]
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
        days_remaining=None,
        error=None,
        period_dates=None,
        phase_summaries=None,
    ):
        # This is the handoff from the app/calculator to the display. The UI
        # formats the returned values and does not calculate the next period.
        nonlocal recorded_dates, predicted_date, cycle_start, cycle_length_days, phase_by_day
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

        latest_date = max(recorded_dates) if recorded_dates else _as_date(last_start_date)
        try:
            cycle_length_days = int(cycle_length) if cycle_length is not None else None
        except (TypeError, ValueError):
            cycle_length_days = None
        predicted_date = _as_date(next_period)
        # Forecast the colored phase blocks from the upcoming predicted start;
        # entered historical starts remain separately marked on the calendar.
        cycle_start = predicted_date or latest_date
        if predicted_date:
            month_state.update(year=predicted_date.year, month=predicted_date.month)
        latest_text = latest_date.strftime("%b %d, %Y") if latest_date else "Not recorded"
        cycle_text = f"{cycle_length_days} days" if cycle_length_days is not None else "Not calculated"
        cycle_summary.set(f"Latest start: {latest_text}   •   Cycle length: {cycle_text}")
        phase_by_day = {}
        if cycle_start and cycle_length_days and cycle_length_days > 0:
            # Split the predicted cycle into display-only, non-overlapping bands.
            luteal_start = max(1, cycle_length_days - ASSUMED_LUTEAL_DAYS + 1)
            ovulation_end = luteal_start - 1
            ovulation_start = max(
                1, ovulation_end - OVULATION_WINDOW_DAYS + 1
            )
            period_end = min(DEFAULT_BLEED_DAYS, ovulation_start - 1)
            ranges = {
                "Period": (1, period_end),
                "Follicular": (period_end + 1, ovulation_start - 1),
                "Ovulation": (ovulation_start, ovulation_end),
                "Luteal": (luteal_start, cycle_length_days),
            }
            for phase, (first_day, last_day) in ranges.items():
                if first_day <= last_day:
                    phase_values[phase].set(f"Days {first_day}–{last_day}")
                    for cycle_day in range(first_day, last_day + 1):
                        phase_by_day[cycle_day] = phase
                else:
                    phase_values[phase].set("No days in estimate")
        else:
            phase_values["Period"].set("Waiting for cycle length")
            for phase in ("Follicular", "Ovulation", "Luteal"):
                phase_values[phase].set("Waiting for calculation")

        if phase_summaries:
            for phase in ("Period", "Follicular", "Ovulation", "Luteal"):
                if phase in phase_summaries:
                    phase_values[phase].set(phase_summaries[phase])

        if next_period:
            next_period_value.set(
                predicted_date.strftime("%B %d, %Y") if predicted_date else str(next_period)
            )
            if days_remaining is None:
                countdown_value.set("")
            elif days_remaining > 0:
                unit = "day" if days_remaining == 1 else "days"
                countdown_value.set(f"In {days_remaining} {unit}")
            elif days_remaining == 0:
                countdown_value.set("Expected today")
            else:
                days_ago = abs(days_remaining)
                unit = "day" if days_ago == 1 else "days"
                countdown_value.set(f"Estimated date was {days_ago} {unit} ago")
        else:
            next_period_value.set("Not calculated yet")
            countdown_value.set("")
        error_message.set(error or "")
        refresh_calendar()

    def scroll_with_wheel(event):
        # Support macOS trackpads and mouse wheels across common platforms.
        if getattr(event, "num", None) == 4:
            units = -1
        elif getattr(event, "num", None) == 5:
            units = 1
        elif abs(event.delta) >= 120:
            units = -int(event.delta / 120)
        else:
            units = -1 if event.delta > 0 else 1
        canvas.yview_scroll(units, "units")
        return "break"

    def bind_wheel_to_children(widget):
        # Bind to child widgets too, since pointer events target the day cells/cards.
        for event_name in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            widget.bind(event_name, scroll_with_wheel, add="+")
        for child in widget.winfo_children():
            bind_wheel_to_children(child)

    bind_wheel_to_children(content)

    refresh_calendar()
    return page, update_results
