import time
import tkinter as tk
from tkinter import messagebox
from pynput import mouse

def show_diagnostic_screen():
    root = tk.Tk()
    root.attributes('-fullscreen', True)
    root.attributes('-topmost', True)
    root.configure(bg='black')
    root.protocol("WM_DELETE_WINDOW", lambda: None)

    def check_password(event=None):
        if entry.get() == "2211":
            root.destroy()
        else:
            messagebox.showerror("Error", "Incorrect diagnostic code!")
            entry.delete(0, tk.END)

    label_title = tk.Label(
        root, 
        text="CRITICAL SYSTEM ERROR - 0x000000EF", 
        font=("Courier", 28, "bold"), 
        fg="red", 
        bg="black"
    )
    label_title.pack(pady=80)

    label_msg = tk.Label(
        root, 
        text="Automated Hardware & Memory Diagnostic in Progress...\nPlease do not turn off your PC.", 
        font=("Courier", 14), 
        fg="white", 
        bg="black"
    )
    label_msg.pack(pady=15)

    # Countdown timer label
    time_left = 25
    label_timer = tk.Label(
        root, 
        text=f"Estimated time remaining: {time_left} seconds", 
        font=("Courier", 16, "bold"), 
        fg="yellow", 
        bg="black"
    )
    label_timer.pack(pady=15)

    entry = tk.Entry(
        root, 
        font=("Courier", 20), 
        show="*", 
        justify="center",
        bg="#222222",
        fg="white",
        insertbackground="white"
    )
    entry.pack(pady=15)
    entry.focus()

    btn = tk.Button(
        root, 
        text="Run Diagnostics", 
        font=("Courier", 14, "bold"), 
        command=check_password, 
        bg="gray", 
        fg="black",
        padx=10,
        pady=5
    )
    btn.pack(pady=10)

    root.bind('<Return>', check_password)

    def update_timer(seconds):
        nonlocal time_left
        if seconds > 0:
            time_left = seconds
            label_timer.config(text=f"Estimated time remaining: {time_left} seconds")
            root.after(1000, update_timer, seconds - 1)
        else:
            label_timer.config(text="Diagnostics complete! Restoring system...", fg="green")
            root.after(1500, root.destroy)

    # Start the 25-second countdown loop
    root.after(1000, update_timer, time_left - 1)

    root.mainloop()

def on_click(x, y, button, pressed):
    if pressed:
        listener.stop()
        show_diagnostic_screen()

# Listen for the first mouse click to trigger the process
with mouse.Listener(on_click=on_click) as listener:
    listener.join()
