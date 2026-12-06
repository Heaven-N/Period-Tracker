def open_questionnaire(parent=None, on_submit=None):

    import tkinter as tk
    from tkinter import ttk

    MARGIN = 20
    BOTTOM_MARGIN = 100


    root = tk.Toplevel(parent) if parent is not None else tk.Tk()
    if parent is not None:
        root.transient(parent)
        root.grab_set()

    root.title("Mobile App")

    root.geometry("360x640")
    root.configure(bg = "#33484D")
    def question1():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        label = tk.Label(frame,
                        text="How old are you",
                        bg="lightblue",
                        font=("Arial", 16),
                        wraplength = root.winfo_width()
                        )

        label.place(relx=0.5, rely=0.01, anchor="n")

        answer = tk.StringVar()
        frame.answer = answer

        entry = tk.Entry(frame, textvariable = answer)
        entry.place(relx=0.5, rely=0.9, anchor="s")
        
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)

        return frame
        


    def question2():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        content = tk.Frame(frame, bg="#87D1E3")
        content.place(relx=0.5, rely=0.1, anchor="n")

        label = tk.Label(
            content,
            text="Gender",
            bg="lightblue",
            font=("Arial", 16)
        )
        label.pack(pady=(0, 40))

        answer = tk.StringVar()
        frame.answer = answer

        rb1 = tk.Radiobutton(content, text="Male", variable=answer, value="Male")
        rb2 = tk.Radiobutton(content, text="Female", variable=answer, value="Female")

        rb1.pack(anchor="center")
        rb2.pack(anchor="center")

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)


        return frame

    def question3():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        label = tk.Label(frame,
                        text="At what age did you start menstrating?",
                        bg="lightblue",
                        font=("Arial", 16),
                        wraplength = root.winfo_width())
        
        label.place(relx=0.5, rely=0.01, anchor="n")

        answer = tk.StringVar()
        frame.answer = answer

        entry = tk.Entry(frame, textvariable= answer)
        entry.place(relx=0.5, rely=0.9, anchor="s")
        
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
            label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)

        return frame
        

    def question4():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        content = tk.Frame(frame, bg="#87D1E3")
        content.place(relx=0.5, rely=0.1, anchor="n")

        label = tk.Label(
            content,
            text="Are you currently menstrating?",
            bg="lightblue",
            font=("Arial", 16)
        )
        label.pack(pady=(0, 40))

        answer = tk.StringVar()
        frame.answer = answer

        rb1 = tk.Radiobutton(content, text="Yes", variable=answer, value="Yes")
        rb2 = tk.Radiobutton(content, text="No", variable=answer, value="No")

        rb1.pack(anchor="center")
        rb2.pack(anchor="center")

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)

        return frame

    def question5():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        label = tk.Label(frame,
                        text="How regular are you menstral cycles?",
                        bg="lightblue",
                        font=("Arial", 16),
                        wraplength = root.winfo_width()
                        )
        
        label.place(relx=0.5, rely=0.01, anchor="n")

        answer = tk.StringVar()
        frame.answer = answer
        dropdown = ttk.Combobox(frame, textvariable = answer, values=["Never", "Occasionally", "Regularly", "Irregularly"])
        dropdown.place(relx=0.5, rely=0.9, anchor="s")
        
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)
        
        return frame

    def question6():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        label = tk.Label(frame,
                        text="On average, how may days does you cycle last?",
                        bg="lightblue",
                        font=("Arial", 16),
                        wraplength = root.winfo_width()
                        )
        
        label.place(relx=0.5, rely=0.01, anchor="n")

        answer = tk.StringVar()
        frame.answer = answer
        entry = ttk.Combobox(frame, textvariable= answer, values=["Less than 21", "21 – 28", "29 – 35", "More than 35"])
        entry.place(relx=0.5, rely=0.9, anchor="s")
        
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)


        return frame

    def question7():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        label = tk.Label(frame,
                        text="How long does your flow last?",
                        bg="lightblue",
                        font=("Arial", 16),
                        wraplength = root.winfo_width()
                        )
        
        label.place(relx=0.5, rely=0.01, anchor="n")
        answer = tk.StringVar()
        frame.answer = answer

        entry = ttk.Combobox(frame, textvariable= answer, values=["1–2 days", "3–4 days", "5–7 days", "More than 7 days"])
        entry.place(relx=0.5, rely=0.9, anchor="s")
        
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)


        return frame

    def question8():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        label = tk.Label(frame, text="How would you describe the heaviness of your flow", bg="lightblue", font=("Arial", 16), wraplength = root.winfo_width())

        label.place(relx=0.5, rely=0.01, anchor="n")

        answer = tk.StringVar()
        frame.answer = answer
        entry = ttk.Combobox(frame, textvariable= answer, values=["Light", "Moderate", "Heavy", "Very heavy"])
        entry.place(relx=0.5, rely=0.9, anchor="s")
        
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)

        return frame

    def question9():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        content = tk.Frame(frame, bg="#87D1E3")
        content.place(relx=0.5, rely=0.1, anchor="n")

        label = tk.Label(content,
                        text="Which symptions do you experience during you cycle?",
                        bg="lightblue",
                        font=("Arial", 16),
                        wraplength = root.winfo_width()
                        )
        
        label.pack(pady=(0, 40))

        options = ["Cramps", "Headaches", "Fatigue", "Mood swings", "Bloating", "Breast tenderness", "Acne"]
        vars = {}
        for item in options:
            vars[item] = tk.BooleanVar()
            tk.Checkbutton(content, text = item, variable = vars[item]).pack(anchor="center")

        def selected_options():
            answer = [item for item, var in vars.items() if var.get()]
            return answer

        frame.answer = selected_options
            
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)
        return frame


    def question10():
        frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
        frame.grid(row=1, column=1, sticky="nsew")
        frame.grid_propagate(False)

        label = tk.Label(frame,
                        text="How often do you miss work or school due to menstrual symptoms?",
                        bg="lightblue",
                        font=("Arial", 16),
                        wraplength = root.winfo_width()
                        )

        label.place(relx=0.5, rely=0.01, anchor="n")

        answer = tk.StringVar()
        frame.answer = answer
        entry = ttk.Combobox(frame, textvariable=answer, values=["Never", "Rarely", "Sometimes", "Often", "Always"])
        entry.place(relx=0.5, rely=0.9, anchor="s")
        
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

        def update_wrap(event):
                label.config(wraplength=event.width)

        frame.bind("<Configure>", update_wrap)
        return frame

    question_frames = [ question1 , question2, question3, question4, question5,
                #Possible break
                question6, question7, question8, question9, question10]

    question_responses = {}
    response_keys = [
        "Age",
        "Gender",
        "Age periods started",
        "Currently menstruating",
        "Cycle regularity",
        "Cycle length",
        "Flow length",
        "Flow heaviness",
        "Symptoms",
        "Missed work or school",
    ]

    # --- Configure grid ---
    # Outer rows/columns have fixed size (the margin)
    root.rowconfigure(0, minsize=MARGIN)
    root.rowconfigure(2, minsize=BOTTOM_MARGIN)
    root.columnconfigure(0, minsize=MARGIN)
    root.columnconfigure(2, minsize=MARGIN)

    # Middle row/column expands
    root.rowconfigure(1, weight=1)
    root.columnconfigure(1, weight=1)

    intro_frame = tk.Frame(root, bg="#87D1E3" , width=200 , height=500)
    intro_frame.grid(row=1, column=1, sticky="nsew")
    intro_frame.grid_propagate(False)

    label = tk.Label(intro_frame,
                    text="Let's begin the questionnaire!",
                    bg="lightblue",
                    font=("Arial", 16),
                    wraplength = root.winfo_width()
                    )
    label.place(relx=0.5, rely=0.01, anchor="n")

    intro_btn = tk.Button(root, text="Begin", relief= "flat")
    intro_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

    next_btn = tk.Button(root, text="Next", relief= "flat")

    submit_btn = tk.Button(root, text="Submit", relief= "flat")


    def update_wrap(event):
        label.config(wraplength=event.width)

    index = 0
    current_frame = intro_frame

    def start_questions():
        nonlocal index, current_frame
        current_frame.destroy()
        intro_btn.grid_forget()
        index = 0
        current_frame = question_frames[index]()
        submit_btn.grid_forget()
        next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)

    def collect_current_answer():
        answer = current_frame.answer
        response = answer() if callable(answer) else answer.get()
        question_responses[response_keys[index]] = response

    def advance_question():
        nonlocal index, current_frame
        collect_current_answer()

        current_frame.destroy()
        if index < len(question_frames) - 1:
            index += 1
            current_frame = question_frames[index]()
            if index == len(question_frames) - 1:
                next_btn.grid_forget()
                submit_btn.grid(row=2, column=1, sticky="s", padx=0, pady=20)
            else:
                submit_btn.grid_forget()
                next_btn.grid(row=2, column=1, sticky="se", padx=0, pady=20)
            return

        if on_submit is not None:
            on_submit(dict(question_responses))
        root.destroy()

    intro_frame.bind("<Configure>", update_wrap)
    intro_btn.config(command=start_questions)
    next_btn.config(command=advance_question)
    submit_btn.config(command=advance_question)

    if parent is None:
        root.mainloop()
