# calculator.py
import tkinter as tk

# ---------- konfigurasi warna (ubah sesuai contoh desain) ----------
BG = "#0f1724"        # background window
DISPLAY_BG = "#111827" # background display
BTN_BG = "#1f2937"     # tombol angka
OP_BG = "#2563eb"      # tombol operator (biru)
ACCENT = "#ef4444"     # tombol C / clear (merah)
TEXT_COLOR = "white"

# ---------- fungsi kalkulasi ----------
def append_char(c):
    current = display_var.get()
    # jika display default "0", ganti; agar tidak ada leading zero jelek
    if current == "0" and c != ".":
        display_var.set(c)
    else:
        display_var.set(current + c)

def clear_all():
    display_var.set("0")

def backspace():
    s = display_var.get()
    if len(s) <= 1:
        display_var.set("0")
    else:
        display_var.set(s[:-1])

def calculate():
    expr = display_var.get()
    try:
        # aman-ish: hanya ijinkan karakter tertentu
        allowed = "0123456789+-*/.()% "
        if any(ch not in allowed for ch in expr):
            raise ValueError("Illegal characters")
        # eval untuk ekspresi sederhana (+-*/, persen)
        # support persen: treat '%' as '/100'
        expr = expr.replace("%", "/100")
        result = eval(expr, {"__builtins__":{}})
        # hapus .0 kalau integer
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        display_var.set(str(result))
    except Exception:
        display_var.set("Error")

def add_operator(op):
    current = display_var.get()
    # jaga supaya tidak ada dua operator berturut-turut
    if current and current[-1] in "+-*/":
        display_var.set(current[:-1] + op)
    else:
        display_var.set(current + op)

# ---------- buat UI ----------
root = tk.Tk()
root.title("Kalkulator - UI Tkinter")
root.configure(bg=BG)
root.geometry("360x520")
root.resizable(False, False)

# display
display_var = tk.StringVar(value="0")
display = tk.Entry(root, textvariable=display_var, font=("Inter", 28),
                   bd=0, bg=DISPLAY_BG, fg=TEXT_COLOR, justify="right", relief="flat")
display.place(x=14, y=20, width=332, height=100)

# container tombol (menggunakan frame agar rapih)
frame = tk.Frame(root, bg=BG)
frame.place(x=14, y=140, width=332, height=360)

btn_cfg = {"font": ("Inter", 18), "bd": 0, "fg": TEXT_COLOR, "activebackground": "#374151"}

# baris tombol: menggunakan grid (4 kolom)
buttons = [
    # (label, row, col, colspan, bg, command)
    ("C", 0, 0, 1, ACCENT, lambda: clear_all()),
    ("⌫", 0, 1, 1, BTN_BG, lambda: backspace()),
    ("%", 0, 2, 1, BTN_BG, lambda: append_char("%")),
    ("/", 0, 3, 1, OP_BG, lambda: add_operator("/")),

    ("7", 1, 0, 1, BTN_BG, lambda: append_char("7")),
    ("8", 1, 1, 1, BTN_BG, lambda: append_char("8")),
    ("9", 1, 2, 1, BTN_BG, lambda: append_char("9")),
    ("*", 1, 3, 1, OP_BG, lambda: add_operator("*")),

    ("4", 2, 0, 1, BTN_BG, lambda: append_char("4")),
    ("5", 2, 1, 1, BTN_BG, lambda: append_char("5")),
    ("6", 2, 2, 1, BTN_BG, lambda: append_char("6")),
    ("-", 2, 3, 1, OP_BG, lambda: add_operator("-")),

    ("1", 3, 0, 1, BTN_BG, lambda: append_char("1")),
    ("2", 3, 1, 1, BTN_BG, lambda: append_char("2")),
    ("3", 3, 2, 1, BTN_BG, lambda: append_char("3")),
    ("+", 3, 3, 1, OP_BG, lambda: add_operator("+")),

    ("0", 4, 0, 2, BTN_BG, lambda: append_char("0")),
    (".", 4, 2, 1, BTN_BG, lambda: append_char(".")),
    ("=", 4, 3, 1, "#10b981", lambda: calculate()),
]

for (text, r, c, colspan, bgc, cmd) in buttons:
    b = tk.Button(frame, text=text, bg=bgc, command=cmd, **btn_cfg)
    b.grid(row=r, column=c, columnspan=colspan, sticky="nsew", padx=6, pady=8)

# buat grid agar tombol merata
for i in range(5):      # 5 baris
    frame.rowconfigure(i, weight=1)
for j in range(4):      # 4 kolom
    frame.columnconfigure(j, weight=1)

root.mainloop()
