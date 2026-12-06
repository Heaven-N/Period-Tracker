"""Placeholder Period tracking tab."""

from tkinter import ttk


def build_tab(notebook):
    page = ttk.Frame(notebook, padding=16)
    notebook.add(page, text="Period tracking")
    ttk.Label(page, text="Period tracking", style="Title.TLabel").pack(anchor="w")
    return page
