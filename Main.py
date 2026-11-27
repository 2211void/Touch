import tkinter as tk
from tkinter import messagebox
from pynput import mouse

def show_crash_screen():
    # Stop the mouse listener so it doesn't keep triggering
    listener.stop()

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
    label_title.pack(pady=120)

    label_msg = tk.Label(
        root, 
        text="Your PC ran into a problem and needs to restart.\nEnter diagnostic password (2211) to run recovery:", 
        font=("Courier", 14), 
        fg="white", 
        bg="black"
    )
    label_msg.pack(pady=20)

    entry = tk.Entry(
        root, 
        font=("Courier", 20), 
        show="*", 
        justify="center",
        bg="#222222",
        fg="white",
        insertbackground="white"
    )
    entry.pack(pady=20)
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
    root.mainloop()

def on_click(x, y, button, pressed):
    if pressed:
        # Trigger the crash screen on the first click anywhere
        show_crash_screen()

# Start listening for mouse clicks in the background
with mouse.Listener(on_click=on_click) as listener:
    listener.join()
