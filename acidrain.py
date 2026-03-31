"""
AcidRain Loader
Created by Oskarcatnap
"""

import customtkinter as ctk
import threading
import os
import requests
import tempfile
import subprocess
import tkinter as tk
from tkinter import messagebox

# ── Theme ──────────────────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

TEAL   = "#00FFCC"
YELLOW = "#FFE033"
BG     = "#0A0D12"
CARD   = "#111620"
CARD2  = "#161C2A"
TEXT   = "#E8EDF5"
MUTED  = "#4A5568"
DANGER = "#FF4D6A"


# ── Window ─────────────────────────────────────────────────────────────────
app = ctk.CTk()
app.title("AcidRain Loader")
app.geometry("520x600")
app.resizable(False, False)
app.configure(fg_color=BG)

app.update_idletasks()
x = (app.winfo_screenwidth()  - 520) // 2
y = (app.winfo_screenheight() - 600) // 2
app.geometry(f"520x600+{x}+{y}")

# ── Canvas background ──────────────────────────────────────────────────────
canvas = tk.Canvas(app, bg=BG, highlightthickness=0, width=520, height=600)
canvas.place(x=0, y=0)
for i in range(0, 520, 40):
    canvas.create_line(i, 0, i, 600, fill="#131924", width=1)
for j in range(0, 600, 40):
    canvas.create_line(0, j, 520, j, fill="#131924", width=1)
canvas.create_oval(-60, -60, 220, 220, fill="#002A22", outline="")
canvas.create_oval(300, 400, 600, 700, fill="#1A1A00", outline="")

# ── Logo ───────────────────────────────────────────────────────────────────
logo_frame = ctk.CTkFrame(app, fg_color="transparent")
logo_frame.place(relx=0.5, rely=0.18, anchor="center")

ctk.CTkLabel(
    logo_frame,
    text="ACID",
    font=ctk.CTkFont(family="Courier New", size=52, weight="bold"),
    text_color=TEAL,
).pack(side="left")

ctk.CTkLabel(
    logo_frame,
    text="RAIN",
    font=ctk.CTkFont(family="Courier New", size=52, weight="bold"),
    text_color=YELLOW,
).pack(side="left")

ctk.CTkLabel(
    app,
    text="Universal Software Loader  //  v1.0",
    font=ctk.CTkFont(family="Courier New", size=11),
    text_color=MUTED,
).place(relx=0.5, rely=0.30, anchor="center")

ctk.CTkFrame(app, height=1, fg_color=MUTED, width=380).place(
    relx=0.5, rely=0.35, anchor="center"
)

# ── Card ───────────────────────────────────────────────────────────────────
card = ctk.CTkFrame(app, width=400, height=230, fg_color=CARD, corner_radius=20)
card.place(relx=0.5, rely=0.57, anchor="center")
card.pack_propagate(False)

inner = ctk.CTkFrame(card, fg_color="transparent")
inner.pack(expand=True, fill="both", padx=30, pady=22)

ctk.CTkLabel(
    inner,
    text="JELLO STORE",
    font=ctk.CTkFont(family="Courier New", size=20, weight="bold"),
    text_color=TEXT,
).pack(anchor="w")

ctk.CTkLabel(
    inner,
    text="Your all-in-one repository manager.\nInstall apps straight from GitHub.",
    font=ctk.CTkFont(family="Courier New", size=11),
    text_color=MUTED,
    justify="left",
).pack(anchor="w", pady=(4, 12))

# Progress bar wrapper — starts at height=0 (invisible), expands when needed
prog_wrapper = ctk.CTkFrame(inner, fg_color="transparent", height=0)
prog_wrapper.pack(fill="x")
prog_wrapper.pack_propagate(False)

progress_bar = ctk.CTkProgressBar(
    prog_wrapper,
    mode="indeterminate",
    progress_color=TEAL,
    fg_color=CARD2,
    height=6,
)

btn = ctk.CTkButton(
    inner,
    text="Install Jello Store",
    font=ctk.CTkFont(family="Courier New", size=13, weight="bold"),
    fg_color=TEAL,
    text_color="#000000",
    hover_color="#00CCAA",
    height=44,
    corner_radius=12,
)
btn.pack(fill="x", pady=(8, 0))

# ── Status label ───────────────────────────────────────────────────────────
status_label = ctk.CTkLabel(
    app,
    text="",
    font=ctk.CTkFont(family="Courier New", size=11),
    text_color=MUTED,
)
status_label.place(relx=0.5, rely=0.82, anchor="center")

# ── Footer ─────────────────────────────────────────────────────────────────
ctk.CTkLabel(
    app,
    text="Created by Oskarcatnap",
    font=ctk.CTkFont(family="Courier New", size=10),
    text_color=MUTED,
).place(relx=1.0, rely=1.0, anchor="se", x=-14, y=-10)

ctk.CTkLabel(
    app,
    text="◈ ACID",
    font=ctk.CTkFont(family="Courier New", size=10),
    text_color=TEAL,
).place(x=14, rely=1.0, anchor="sw", y=-10)


# ── Helpers ────────────────────────────────────────────────────────────────
def _show_progress():
    prog_wrapper.configure(height=14)
    progress_bar.pack(fill="x", pady=(0, 4))
    progress_bar.start()

def _hide_progress():
    progress_bar.stop()
    progress_bar.pack_forget()
    prog_wrapper.configure(height=0)


# ── Download logic ─────────────────────────────────────────────────────────
def download_and_run():
    """
    Downloads the installer and launches it.
    ──────────────────────────────────────────────────────────────
    INSERT_DIRECT_DOWNLOAD_LINK_HERE
    ──────────────────────────────────────────────────────────────
    Replace the placeholder URL below with the actual download URL.
    """
    DOWNLOAD_URL = "https://github.com/Oskarcatnap/jello_store/releases/download/alpha/jello_store.exe"

    def _err(msg):
        app.after(0, _hide_progress)
        app.after(0, lambda: btn.configure(
            state="normal", text="Install Jello Store", fg_color=TEAL
        ))
        app.after(0, lambda: status_label.configure(
            text=f"✖  {msg}", text_color=DANGER
        ))
        app.after(0, lambda: messagebox.showerror("AcidRain — Error", msg))

    def task():
        try:
            app.after(0, lambda: btn.configure(
                state="disabled", text="Downloading…", fg_color=MUTED
            ))
            app.after(0, _show_progress)
            app.after(0, lambda: status_label.configure(
                text="⬇  Fetching Jello Store…", text_color=TEAL
            ))

            response = requests.get(DOWNLOAD_URL, stream=True, timeout=30)
            response.raise_for_status()

            total = int(response.headers.get("content-length", 0))
            downloaded = 0

            suffix = os.path.splitext(DOWNLOAD_URL)[-1] or ".exe"
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    tmp.write(chunk)
                    downloaded += len(chunk)
                    if total:
                        pct = downloaded / total * 100
                        app.after(0, lambda p=pct: status_label.configure(
                            text=f"⬇  Downloading… {p:.0f}%", text_color=TEAL
                        ))
            tmp.close()

            app.after(0, lambda: status_label.configure(
                text="🚀  Launching installer…", text_color=YELLOW
            ))
            subprocess.Popen([tmp.name], shell=True)

            app.after(0, _hide_progress)
            app.after(0, lambda: btn.configure(
                state="normal", text="Install Jello Store", fg_color=TEAL
            ))
            app.after(0, lambda: status_label.configure(
                text="✔  Done! Check your taskbar.", text_color=TEAL
            ))

        except requests.exceptions.ConnectionError:
            _err("Network error — check your internet connection.")
        except requests.exceptions.Timeout:
            _err("Request timed out. Try again later.")
        except requests.exceptions.HTTPError as e:
            _err(f"Server returned an error: {e}")
        except Exception as e:
            _err(f"Unexpected error:\n{e}")

    threading.Thread(target=task, daemon=True).start()


btn.configure(command=download_and_run)

# ── Run ────────────────────────────────────────────────────────────────────
app.mainloop()
