import tkinter as tk
import os

LOG_FILE = "keylog.txt"
logging_enabled = False


# --- Key Capture ---
def on_key(event):
    if not logging_enabled:
        return

    key = event.char if event.char else f"[{event.keysym}]"

    display.insert(tk.END, key)
    display.see(tk.END)

    with open(LOG_FILE, "a") as f:
        f.write(key)


# --- Controls ---
def start():
    global logging_enabled
    logging_enabled = True
    status.config(text="● Logging Active", fg="#00ff9f")


def stop():
    global logging_enabled
    logging_enabled = False
    status.config(text="● Stopped", fg="#ff4d6d")


def view_logs():
    if os.path.exists(LOG_FILE):
        win = tk.Toplevel(root)
        win.title("Logs")
        win.geometry("400x300")
        win.configure(bg="#181825")

        box = tk.Text(win,
                      bg="#2b2b3c",
                      fg="white",
                      insertbackground="white",
                      font=("Consolas", 12),
                      relief="flat",
                      padx=10,
                      pady=10)
        box.pack(fill="both", expand=True, padx=10, pady=10)

        with open(LOG_FILE, "r") as f:
            box.insert(tk.END, f.read())


def clear_logs():
    open(LOG_FILE, "w").close()
    display.delete("1.0", tk.END)
    status.config(text="● Logs Cleared", fg="#ffaa00")


# --- UI ---
root = tk.Tk()
root.title("Keylogger Tool")
root.geometry("520x500")
root.configure(bg="#181825")

# --- Title ---
tk.Label(root,
         text="⌨️ Keylogger Tool",
         font=("Arial", 18, "bold"),
         bg="#181825",
         fg="white").pack(pady=15)

# --- Card ---
card = tk.Frame(root, bg="#232336")
card.pack(padx=20, pady=10, fill="both", expand=True)

# --- Status ---
status = tk.Label(card,
                  text="● Idle",
                  font=("Arial", 12),
                  bg="#232336",
                  fg="white")
status.pack(pady=10)

# --- Display ---
display = tk.Text(card,
                  height=10,
                  bg="#2b2b3c",
                  fg="#ffffff",
                  insertbackground="#00ff9f",
                  font=("Consolas", 14),
                  relief="flat",
                  bd=10,
                  padx=10,
                  pady=10)
display.pack(padx=20, pady=10, fill="x")

# --- Button Frame ---
btn_frame = tk.Frame(card, bg="#232336")
btn_frame.pack(pady=15)


# --- Button Style ---
def btn(parent, text, color, cmd):
    return tk.Button(
        parent,
        text=text,
        command=cmd,
        bg=color,
        fg="black" if color == "#00ff9f" else "white",
        activebackground=color,
        activeforeground="white",
        relief="flat",
        bd=0,
        font=("Arial", 11, "bold"),
        width=16,
        height=2,
        cursor="hand2"
    )


# --- Create Buttons ---
start_btn = btn(btn_frame, "▶ Start Logging", "#00ff9f", start)
stop_btn = btn(btn_frame, "⏹ Stop Logging", "#ff4d6d", stop)
view_btn = btn(btn_frame, "📄 View Logs", "#2f2f4f", view_logs)
clear_btn = btn(btn_frame, "🧹 Clear Logs", "#3a3a5f", clear_logs)

# --- Place Buttons (THIS WAS MISSING) ---
start_btn.grid(row=0, column=0, padx=10, pady=8)
stop_btn.grid(row=0, column=1, padx=10, pady=8)
view_btn.grid(row=1, column=0, padx=10, pady=8)
clear_btn.grid(row=1, column=1, padx=10, pady=8)


# --- Bind Keys ---
root.bind("<Key>", on_key)

# --- Run ---
root.mainloop()