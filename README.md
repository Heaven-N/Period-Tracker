# Period Tracker

A Tkinter period-tracking group project. The app collects questionnaire answers and period information, estimates the next period start date, and displays the estimate on a calendar.

## Run the app

There is no separate compile step. Open Terminal, go to the project folder, and run the app with Python 3:

```bash
cd ~/Desktop/Period-Tracker
python3 Period_pros_project.py
```

## Project files

- `Period_pros_project.py` — starts the app, handles navigation, and connects the screens and calculation.
- `questionnaire.py` — displays the questionnaire and returns submitted answers to the app.
- `user_info.py` — displays the account name and questionnaire answers.
- `period_input.py` — collects the most recent period start date and cycle length.
- `period_logic.py` — validates those inputs, predicts the next period start date, and calculates days remaining.
- `user_results.py` — displays the calendar, estimated phase colors, and next-period countdown.

## Calculation notes

The current app predicts the next period from one period start date and a cycle length. The Results calendar uses simple display assumptions: five bleeding days, a three-day ovulation window, and a fourteen-day luteal phase. These are estimates for the project display.

The CSV files and `Cycle_Length.ipynb` are not currently read by the running app. Keep them in the main branch only if the group needs them for the project submission or plans to connect the dataset.
