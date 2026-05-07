from tkinter import *
import time
from tkinter import messagebox


start_time = None

def start_timer(event):
    global start_time
    start_time = time.time()

def check_time():
    global start_time

    if start_time is not None:
        elapsed = time.time() - start_time
        remaining_time = max(0, 5 - elapsed)

        progress = int((remaining_time / 5) * 10)
        bar = "█" * progress + "-" * (10 - progress)
        timer_label.config(text=bar)


        # 🎨 Farbe ändern
        if remaining_time < 1:
            timer_label.config(fg="red")
        elif remaining_time < 2:
            timer_label.config(fg="orange")
        else:
            timer_label.config(fg="black")


        if elapsed > 5:
            reset_text()

    window.after(100, check_time)


def reset_text():
    global start_time
    text_input.delete("1.0", END)
    timer_label.config(text="")
    start_time = None

def save_text():
    text_user = text_input.get("1.0", END)
    if text_user.strip():
        with open("save_text.txt", "a") as file:
            file.write(text_user)
            reset_text()
        messagebox.showinfo("Erfolg", "Text erfolgreich gespeichert!")
    else:
        messagebox.showwarning("Warnung", "Das Feld ist leer!")

window = Tk()
window.title("The dangerous Writing App")
window.geometry("1200x700")
window.configure(bg="#CFFFE5")


timer_label = Label(window, text="",bg = "#CFFFE5", font=("Helvetica", 48))
timer_label.pack(padx=40, pady=40)

text_input = Text(height=20, width=100)
text_input.bind("<KeyRelease>", start_timer)
text_input.pack()

button = Button(window, text="Save",bg="blue", command=save_text)
button.pack(pady=20)

check_time()

window.mainloop()