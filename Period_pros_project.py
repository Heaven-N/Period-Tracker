import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import questionnaire as q
import period_input
import period_logic
import user_info
import user_results



def handle_signup():
    
    
    username = new_user_entry.get()
    password = new_password_entry.get()

    if username and password:
        messagebox.showinfo("Success!", f"Account created for {username}!")
        q.open_questionnaire(
            parent=root,
            on_submit=lambda answers: open_dashboard(username, answers),
        )
    else:
        messagebox.showwarning("Input failed", f"Please fill out all fields.")

root = tk.Tk()
root.geometry("360x640")

root.title("Mobile App")

def show_frames(frame):
    frame.tkraise()

def open_dashboard(account_name="", questionnaire_answers=None):
    update_profile(account_name, questionnaire_answers)
    welcome_user.config(text=f"Welcome, {account_name}!" if account_name else "Welcome back!")
    notebook.select(0)
    show_frames(logged_frame)

def calculate_period_prediction(period_start, cycle_length):
    try:
        next_period = period_logic.predict_nextPeriod(period_start, cycle_length)
    except ValueError as error:
        period_page.set_message(str(error))
        update_results(error=str(error))
        return

    days_remaining = period_logic.calculate_daysRemaining(next_period)
    period_page.set_message("Prediction calculated. See the Results tab.")
    update_results(
        last_start_date=period_start,
        cycle_length=int(cycle_length),
        next_period=next_period,
        days_remaining=days_remaining,
        error=None,
        period_dates=[period_start],
    )
    notebook.select(2)

welcome_frame = tk.Frame(root, bg="lightpink")
logged_frame = tk.Frame(root, bg="lightblue")
signup_frame = tk.Frame(root, bg="lightyellow")
for frame in (welcome_frame, logged_frame, signup_frame):
    frame.place(relwidth=1, relheight=1)


'''
Welcome portion
'''
title = ttk.Label(
    welcome_frame,
    text="Period Tracker",
    font=("Arial", 20)
)
title.pack(pady=20)

label = tk.Label(welcome_frame, text="Welcome! Please sign in! No account? No worries, sign up!", bg="red", fg="white")

label.pack()


username_entry = ttk.Entry(welcome_frame, font=("Arial", 14))
username_entry.pack(fill="x", padx=20, pady=10)

password_entry = ttk.Entry(welcome_frame, show="*", font=("Arial", 14))
password_entry.pack(fill="x", padx=20, pady=10)

login_btn = ttk.Button(
    welcome_frame,
    text="Login",
    command= lambda: open_dashboard(username_entry.get())
)
login_btn.pack(fill="x", padx=20, pady=20)

signup_btn = tk.Button(welcome_frame, text="Sign up!", bg="lightpink", fg="white", font=("Arial", 11, "bold"), padx=15, pady=5, cursor="hand2", command= lambda: show_frames(signup_frame))

signup_btn.pack(pady=15)

'''
signup
'''
signup_title = tk.Label(
    signup_frame,
    text="Create Account",
    font=("Arial", 20),
    bg="lightyellow"
)
signup_title.pack(pady=20)

new_user_entry = ttk.Entry(signup_frame)
new_user_entry.pack(fill="x", padx=20, pady=10)

new_password_entry = ttk.Entry(signup_frame, show="*")
new_password_entry.pack(fill="x", padx=20, pady=10)

create_btn = tk.Button(
    signup_frame,
    text="Create Account",
    command=handle_signup
)
create_btn.pack(pady=10)

back_btn = tk.Button(
    signup_frame,
    text="Back",
    command=lambda: show_frames(welcome_frame)
)

back_btn.pack()

'''
logged in
'''
logged_title = tk.Label(
    logged_frame,
    text="Dashboard",
    font=("Arial", 20),
    bg="lightblue"
)
logged_title.pack(pady=20)

welcome_user = tk.Label(
    logged_frame,
    text="Welcome back!",
    bg="lightblue"
)
welcome_user.pack()

notebook = ttk.Notebook(logged_frame)
notebook.pack(fill="both", expand=True, padx=6, pady=4)

_profile_page, update_profile = user_info.build_tab(notebook)
period_page = period_input.build_tab(notebook, calculate_period_prediction)
_results_page, update_results = user_results.build_tab(notebook)

logout_btn = tk.Button(
    logged_frame,
    text="Logout",
    command=lambda: show_frames(welcome_frame)
)
logout_btn.pack(pady=20)

show_frames(welcome_frame)
root.mainloop()



