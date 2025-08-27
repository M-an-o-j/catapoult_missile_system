import tkinter as tk
import serial
import time

# Connect Arduino (update COM port!)
arduino = serial.Serial('COM7', 9600, timeout=1)
time.sleep(2)

armed = False

def arm_system():
    global armed
    armed = True
    status_label.config(text="⚡ SYSTEM ARMED ⚡", fg="orange")
    arm_btn.config(state="disabled")
    launch_btn.config(state="normal")

def launch_missile():
    if armed:
        arduino.write(b'1')  # send signal to Arduino
        status_label.config(text="🚀 MISSILE LAUNCHED 🚀", fg="red")
        launch_btn.config(state="disabled")

# Create window
root = tk.Tk()
root.title("Missile Control System")
root.geometry("500x400")
root.configure(bg="black")

# Title Display
title = tk.Label(root, text="MISSILE CONTROL CONSOLE", font=("Courier", 18, "bold"), fg="lime", bg="black")
title.pack(pady=20)

# Status Display
status_label = tk.Label(root, text="System Safe", font=("Courier", 16, "bold"), fg="cyan", bg="black")
status_label.pack(pady=30)

# Arm Button
arm_btn = tk.Button(root, text="ARM", font=("Courier", 16, "bold"), bg="orange", fg="black", command=arm_system, width=12, height=2)
arm_btn.pack(pady=10)

# Launch Button (disabled until armed)
launch_btn = tk.Button(root, text="LAUNCH", font=("Courier", 18, "bold"), bg="red", fg="black", command=launch_missile, width=12, height=2, state="disabled")
launch_btn.pack(pady=20)

# Blinking Warning Light
def blink():
    current_color = warning_label.cget("fg")
    new_color = "red" if current_color == "black" else "black"
    warning_label.config(fg=new_color)
    root.after(500, blink)

warning_label = tk.Label(root, text="⚠ WARNING: HANDLE WITH CARE ⚠", font=("Courier", 14, "bold"), fg="red", bg="black")
warning_label.pack(pady=20)
blink()

root.mainloop()
