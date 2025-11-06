import tkinter as tk
import time

def update_time():
    current_time = time.strftime("%H:%M:%S")
    label.config(text=current_time)
    # Update the label every 1000 ms (1 second)
    label.after(1000, update_time)

# Create the main window
root = tk.Tk()
root.title("Digital Clock")

# Set window size and background color
root.geometry("300x150")
root.configure(bg="black")

# Create a label to display the time
label = tk.Label(
    root,
    font=("Arial", 50, "bold"),
    background="black",
    foreground="cyan"
)
label.pack(anchor="center", expand=True)

# Start the clock
update_time()

# Run the application
root.mainloop()
