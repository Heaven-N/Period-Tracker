"""Account information tab."""

import tkinter as tk
from tkinter import ttk


def build_tab(notebook):
    """Create a read-only profile view and return a profile update function."""
    page = ttk.Frame(notebook, padding=24)
    notebook.add(page, text="Your info")

    ttk.Label(page, text="Your info", style="Title.TLabel").pack(anchor="w")
    ttk.Label(
        page,
        text="Your account details will appear here after you sign in or create an account.",
        wraplength=650,
    ).pack(anchor="w", pady=(6, 20))

    card = ttk.LabelFrame(page, text="Account", padding=14)
    card.pack(fill="x", pady=(0, 14))
    ttk.Label(card, text="Username", style="Hint.TLabel").pack(anchor="w")
    username = tk.StringVar(value="Not signed in")
    ttk.Label(card, textvariable=username, style="Result.TLabel").pack(anchor="w", pady=(3, 0))

    questionnaire_card = ttk.LabelFrame(page, text="Questionnaire answers", padding=10)
    questionnaire_card.pack(fill="both", expand=True, pady=(4, 0))
    answers_text = tk.Text(questionnaire_card, height=10, wrap="word", state="disabled")
    answers_text.pack(fill="both", expand=True)

    def update_profile(account_name, questionnaire_answers=None):
        username.set(account_name.strip() or "Not signed in")
        if questionnaire_answers:
            lines = []
            for question, answer in questionnaire_answers.items():
                if isinstance(answer, list):
                    answer = ", ".join(answer) if answer else "None selected"
                lines.append(f"{question}: {answer or 'Not answered'}")
            summary = "\n".join(lines)
        else:
            summary = "No questionnaire responses available for this session."
        answers_text.configure(state="normal")
        answers_text.delete("1.0", "end")
        answers_text.insert("1.0", summary)
        answers_text.configure(state="disabled")

    return page, update_profile
