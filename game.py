import tkinter as tk
import random
import time
import math

root = tk.Tk()
root.title("Охотник за сокровищами")
root.geometry("500x720")
root.configure(bg="#0b192c")
root.resizable(False, False)

BG = "#0b192c"
PANEL = "#152d45"
GOLD = "#fbbf24"
WHITE = "#f8fafc"
GRAY = "#94a3b8"
GREEN = "#4ade80"
RED = "#fb7185"
BLUE = "#38bdf8"

secret = 0
attempts = 10
time_left = 90
deadline = 0
timer_id = None
playing = False

menu = tk.Frame(root, bg=BG)
game = tk.Frame(root, bg=BG)


def start():
    global secret, attempts, time_left, playing, deadline

    stop_timer()

    secret = random.randint(1, 1000)
    attempts = 10
    time_left = 90
    playing = True
    deadline = time.monotonic() + 90

    menu.pack_forget()
    game.pack(fill="both", expand=True)

    hint.config(text="Начни поиски сокровища!", fg=GOLD)
    entry.config(state="normal")
    button.config(state="normal")

    entry.delete(0, tk.END)
    history.delete(0, tk.END)

    update_energy()
    timer()
    entry.focus()


def stop_timer():
    global timer_id

    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None


def show_menu():
    global playing

    playing = False
    stop_timer()

    game.pack_forget()
    menu.pack(fill="both", expand=True)


def update_energy():
    energy.config(text=f"Заряд сканера: {attempts * 10}%")

    battery.delete("all")

    for i in range(10):
        color = "#334155"

        if i < attempts:
            color = GREEN if attempts > 3 else RED

        battery.create_rectangle(
            i * 40 + 3, 3,
            i * 40 + 37, 23,
            fill=color, outline=""
        )


def timer():
    global time_left, timer_id

    timer_id = None

    if not playing:
        return

    time_left = max(0, math.ceil(deadline - time.monotonic()))

    oxygen.config(
        text=f"Кислород: {time_left} сек.",
        fg=BLUE if time_left > 20 else RED
    )

    oxygen_bar.delete("all")

    oxygen_bar.create_rectangle(
        0, 0, 400, 16,
        fill="#334155", outline=""
    )

    oxygen_bar.create_rectangle(
        0, 0, 400 * time_left / 90, 16,
        fill=BLUE if time_left > 20 else RED,
        outline=""
    )

    if time_left == 0:
        hint.config(
            text=f"Кислород закончился!\nСокровище было на глубине {secret} м.",
            fg=RED
        )
        finish()
    else:
        timer_id = root.after(100, timer)


def finish():
    global playing

    playing = False
    stop_timer()

    entry.config(state="disabled")
    button.config(state="disabled")


def check():
    global attempts

    if not playing:
        return

    if time.monotonic() >= deadline:
        stop_timer()
        timer()
        return

    try:
        depth = int(entry.get())
    except ValueError:
        hint.config(text="Введи целое число!", fg=RED)
        return

    if not 1 <= depth <= 1000:
        hint.config(text="Глубина от 1 до 1000 метров!", fg=RED)
        return

    attempts -= 1
    update_energy()

    if depth == secret:
        hint.config(
            text="СОКРОВИЩЕ НАЙДЕНО!\nЭкспедиция успешна!",
            fg=GREEN
        )

        history.insert(tk.END, f"{depth} м — Сокровище!")
        history.see(tk.END)

        finish()
        return

    elif depth < secret:
        hint.config(text="↓ Погружайся глубже!", fg=GOLD)
        history.insert(tk.END, f"{depth} м — Глубже")

    else:
        hint.config(text="↑ Поднимайся выше!", fg=GOLD)
        history.insert(tk.END, f"{depth} м — Выше")

    history.see(tk.END)
    entry.delete(0, tk.END)

    if attempts == 0:
        hint.config(
            text=f"Сканер разрядился!\nСокровище было на глубине {secret} м.",
            fg=RED
        )
        finish()


tk.Label(
    menu,
    text="ОХОТНИК ЗА\nСОКРОВИЩАМИ",
    font=("Arial", 27, "bold"),
    bg=BG, fg=GOLD
).pack(pady=25)

picture = tk.Canvas(
    menu,
    width=400, height=200,
    bg=BG, highlightthickness=0
)
picture.pack()

for i in range(12):
    x = random.randint(10, 380)
    y = random.randint(10, 170)
    r = random.randint(3, 10)

    picture.create_oval(
        x, y, x + r, y + r,
        outline=BLUE
    )

picture.create_oval(
    90, 5, 310, 195,
    fill=PANEL, outline=""
)

picture.create_rectangle(
    120, 80, 280, 160,
    fill="#92400e", outline=GOLD, width=4
)

picture.create_arc(
    120, 45, 280, 115,
    start=0, extent=180,
    fill="#b45309", outline=GOLD, width=4
)

picture.create_rectangle(
    135, 70, 150, 160,
    fill=GOLD, outline=""
)

picture.create_rectangle(
    250, 70, 265, 160,
    fill=GOLD, outline=""
)

picture.create_rectangle(
    185, 95, 215, 125,
    fill=GOLD, outline=""
)

picture.create_oval(
    196, 103, 204, 111,
    fill=BG, outline=""
)

picture.create_rectangle(
    198, 108, 202, 117,
    fill=BG, outline=""
)

tk.Label(
    menu,
    text="ТВОЯ МИССИЯ",
    font=("Arial", 18, "bold"),
    bg=BG, fg=GOLD
).pack(pady=15)

tk.Label(
    menu,
    text=(
        "На дне океана спрятано древнее сокровище.\n"
        "Его глубина — от 1 до 1000 метров.\n\n"
        "Сканер подскажет, куда плыть:\n"
        "глубже или ближе к поверхности.\n\n"
        "У тебя всего 10 сканирований\n"
        "и 90 секунд запаса кислорода!\n\n"
        "Успей найти затонувшее сокровище!"
    ),
    font=("Arial", 13),
    bg=BG, fg=WHITE,
    justify="center"
).pack(pady=5)

tk.Button(
    menu,
    text="НАЧАТЬ ПОГРУЖЕНИЕ",
    font=("Arial", 15, "bold"),
    bg=GOLD, fg=BG,
    activebackground="#fde68a",
    relief="flat",
    cursor="hand2",
    width=27, height=2,
    command=start
).pack(pady=25)

tk.Label(
    game,
    text="ПОИСК СОКРОВИЩА",
    font=("Arial", 24, "bold"),
    bg=BG, fg=GOLD
).pack(pady=15)

oxygen = tk.Label(
    game,
    text="Кислород: 90 сек.",
    font=("Arial", 18, "bold"),
    bg=BG, fg=BLUE
)
oxygen.pack(pady=5)

oxygen_bar = tk.Canvas(
    game,
    width=400, height=16,
    bg=BG, highlightthickness=0
)
oxygen_bar.pack(pady=5)

energy = tk.Label(
    game,
    font=("Arial", 16, "bold"),
    bg=BG, fg=WHITE
)
energy.pack(pady=5)

battery = tk.Canvas(
    game,
    width=400, height=26,
    bg=BG, highlightthickness=0
)
battery.pack(pady=5)

hint = tk.Label(
    game,
    font=("Arial", 16, "bold"),
    bg=PANEL, fg=GOLD,
    width=34, height=3,
    wraplength=420
)
hint.pack(pady=15)

tk.Label(
    game,
    text="Введи глубину в метрах",
    font=("Arial", 13),
    bg=BG, fg=GRAY
).pack()

entry = tk.Entry(
    game,
    font=("Arial", 28, "bold"),
    bg=PANEL, fg=WHITE,
    insertbackground=WHITE,
    justify="center",
    relief="flat",
    width=15
)
entry.pack(pady=10)

button = tk.Button(
    game,
    text="СКАНИРОВАТЬ",
    font=("Arial", 15, "bold"),
    bg=GOLD, fg=BG,
    activebackground="#fde68a",
    relief="flat",
    cursor="hand2",
    width=25,
    command=check
)
button.pack(pady=5)

tk.Label(
    game,
    text="ЖУРНАЛ ПОГРУЖЕНИЯ",
    font=("Arial", 12, "bold"),
    bg=BG, fg=GRAY
).pack(pady=10)

history = tk.Listbox(
    game,
    font=("Arial", 13),
    bg=PANEL, fg=WHITE,
    relief="flat",
    highlightthickness=0,
    width=35, height=5
)
history.pack()

tk.Button(
    game,
    text="Новая экспедиция",
    font=("Arial", 12, "bold"),
    bg="#334155", fg=WHITE,
    relief="flat",
    cursor="hand2",
    width=25,
    command=start
).pack(pady=10)

tk.Button(
    game,
    text="Главное меню",
    font=("Arial", 12),
    bg=BG, fg=GRAY,
    relief="flat",
    cursor="hand2",
    command=show_menu
).pack()

entry.bind("<Return>", lambda event: check())

show_menu()
root.mainloop()