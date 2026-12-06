import tkinter as tk
from tkinter import ttk

root = tk.Tk()

root.title("Mobile App")

root.geometry("360x640")
root.configure(bg = "#33484D")

MARGIN = 20
BOTTOM_MARGIN = 100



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

    #chnage later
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

question_responces = []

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

def change_frame(event):
    global index, current_frame

    if current_frame is not intro_frame:
        answer = current_frame.answer
        response = answer() if callable(answer) else answer.get()
        question_responces.append(response)

    current_frame.destroy()
    intro_btn.grid_forget()     

    if index < len(question_frames) - 1:
        current_frame = question_frames[index]()
        index += 1
    else:
        current_frame = question_frames[index]()
        next_btn.grid_forget()
        submit_btn.grid(row=2, column=1, sticky="s", padx=0, pady=20)
        print(question_responces)
    
        
   

def delete_frame(frame):
    frame.destroy()

intro_frame.bind("<Configure>", update_wrap)
intro_btn.bind("<Button-1>", change_frame)

next_btn.bind("<Button-1>", change_frame)

root.mainloop()

import tkinter as tk
from tkinter import ttk

root = tk.Tk()

root.title("Mobile App")

root.geometry("360x640")
root.configure(bg = "#33484D")

MARGIN = 20
BOTTOM_MARGIN = 100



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

    #chnage later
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

question_responces = []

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

def change_frame(event):
    global index, current_frame

    if current_frame is not intro_frame:
        answer = current_frame.answer
        response = answer() if callable(answer) else answer.get()
        question_responces.append(response)

    current_frame.destroy()
    intro_btn.grid_forget()     

    if index < len(question_frames) - 1:
        current_frame = question_frames[index]()
        index += 1
    else:
        current_frame = question_frames[index]()
        next_btn.grid_forget()
        submit_btn.grid(row=2, column=1, sticky="s", padx=0, pady=20)
        print(question_responces)
    
        
   

def delete_frame(frame):
    frame.destroy()

intro_frame.bind("<Configure>", update_wrap)
intro_btn.bind("<Button-1>", change_frame)

next_btn.bind("<Button-1>", change_frame)

root.mainloop()
