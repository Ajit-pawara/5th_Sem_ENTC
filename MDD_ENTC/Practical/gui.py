import tkinter as tk
from tkinter import ttk
import subprocess
import threading
import sys
import re
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
CLIENT = PROJECT / "client.py"


def run_test():
    run_button.config(state="disabled")
    status.config(text="Running test...")
    output.delete("1.0", tk.END)
    output.insert(tk.END, "Connecting to server...\n")

    def worker():
        try:
            result = subprocess.run(
                [sys.executable, str(CLIENT)],
                cwd=str(PROJECT),
                capture_output=True,
                text=True,
                timeout=120,
            )
            text = result.stdout
            if result.stderr:
                text += "\n" + result.stderr

            data  = re.search(r"Data Sent\s*:\s*(.+)", text)
            time_ = re.search(r"Transfer Time\s*:\s*(.+)", text)
            speed = re.search(r"Throughput\s*:\s*(.+)", text)

            root.after(0, update_dashboard, text, data, time_, speed,
                       result.returncode)
        except Exception as error:
            root.after(0, update_dashboard, str(error), None, None,
                       None, 1)

    threading.Thread(target=worker, daemon=True).start()


def update_dashboard(text, data, time_, speed, code):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)

    data_value.config(text=data.group(1).strip() if data else "--")
    time_value.config(text=time_.group(1).strip() if time_ else "--")
    speed_value.config(text=speed.group(1).strip() if speed else "--")

    status.config(
        text="Test completed ✓" if code == 0 else "Test failed — check output"
    )
    run_button.config(state="normal")


# ---------- GUI Layout ----------
root = tk.Tk()
root.title("Network Performance Analyzer")
root.geometry("760x520")
root.configure(bg="#eef3f9")

style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 11), padding=8)

tk.Label(root, text="Network Performance Analyzer",
         font=("Segoe UI", 20, "bold"),
         bg="#eef3f9", fg="#12345a").pack(pady=(18, 4))

tk.Label(root, text="Computer Networks Lab Mini Project",
         font=("Segoe UI", 10), bg="#eef3f9", fg="#52647a").pack(pady=(0, 18))

cards = tk.Frame(root, bg="#eef3f9")
cards.pack(fill="x", padx=15)


def make_card(title, column):
    card = tk.Frame(cards, bg="white", bd=1, relief="solid")
    card.grid(row=0, column=column, padx=6, sticky="nsew")
    tk.Label(card, text=title, font=("Segoe UI", 10),
             bg="white", fg="#52647a").pack(pady=(14, 5))
    value = tk.Label(card, text="--", font=("Segoe UI", 15, "bold"),
                     bg="white", fg="#087eaa", wraplength=210)
    value.pack(pady=(0, 16))
    return value


for col in range(3):
    cards.columnconfigure(col, weight=1)

data_value  = make_card("DATA SENT", 0)
time_value  = make_card("TRANSFER TIME", 1)
speed_value = make_card("THROUGHPUT", 2)

run_button = ttk.Button(root, text="Run Performance Test", command=run_test)
run_button.pack(pady=15)

status = tk.Label(root, text="Ready", bg="#eef3f9", fg="#34445a")
status.pack()

tk.Label(root, text="Test Output", font=("Segoe UI", 11, "bold"),
         bg="#eef3f9").pack(anchor="w", padx=22, pady=(8, 4))

output = tk.Text(root, height=10, bg="#172235", fg="#e2efff",
                 font=("Consolas", 10), wrap="word")
output.pack(fill="both", expand=True, padx=20, pady=(0, 15))

root.mainloop()