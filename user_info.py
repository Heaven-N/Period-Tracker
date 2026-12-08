"""Account information tab."""

import tkinter as tk
from tkinter import ttk


def build_tab(notebook):
    """Create a read-only profile view and return a profile update function."""
    page = ttk.Frame(notebook)
    notebook.add(page, text="Your info")

    # The profile can be taller than the compact window, so keep it scrollable.
    canvas = tk.Canvas(page, highlightthickness=0)
    scrollbar = tk.Scrollbar(page, orient="vertical", command=canvas.yview, width=14)
    content = ttk.Frame(canvas, padding=16)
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
    # Reserve space for the manual scrollbar before the canvas expands.
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    ttk.Label(content, text="Your info", style="Title.TLabel").pack(anchor="w")
    details_label = ttk.Label(
        content,
        text="Your account details will appear here after you sign in or create an account.",
        wraplength=320,
    )
    details_label.pack(anchor="w", pady=(6, 20))

    card = ttk.LabelFrame(content, text="Account", padding=14)
    card.pack(fill="x", pady=(0, 14))
    ttk.Label(card, text="Username", style="Hint.TLabel").pack(anchor="w")
    username = tk.StringVar(value="Not signed in")
    ttk.Label(card, textvariable=username, style="Result.TLabel").pack(anchor="w", pady=(3, 0))

    questionnaire_card = ttk.LabelFrame(content, text="Questionnaire answers", padding=10)
    questionnaire_card.pack(fill="both", expand=True, pady=(4, 0))
    answers_text = tk.Text(questionnaire_card, height=10, wrap="word", state="disabled")
    answers_text.pack(fill="both", expand=True)

    def resize_content(event):
        # Labels wrap to the tab's current width rather than the desktop width.
        details_label.configure(wraplength=max(180, event.width - 32))

    content.bind("<Configure>", resize_content, add="+")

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
        # Update the visible summary without ever displaying the account password.
        answers_text.configure(state="normal")
        answers_text.delete("1.0", "end")
        answers_text.insert("1.0", summary)
        answers_text.configure(state="disabled")

    return page, update_profile
