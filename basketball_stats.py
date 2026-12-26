
import tkinter as tk
from tkinter import ttk, messagebox

# Store player information
players = []

# Main window
root = tk.Tk()
root.title("StatTrack - Basketball Stats")
root.geometry("850x650")
root.configure(bg="#101827")
root.resizable(False, False)

# Colors
BG = "#101827"
CARD = "#1C293B"
ORANGE = "#F59E0B"
WHITE = "#FFFFFF"
GRAY = "#AAB4C3"

# Title
title = tk.Label(
    root,
    text="STAT TRACK 🏀",
    font=("Arial", 26, "bold"),
    bg=BG,
    fg=ORANGE
)
title.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="BASKETBALL PLAYER STATISTICS",
    font=("Arial", 10),
    bg=BG,
    fg=GRAY
)
subtitle.pack(pady=(0, 20))


# Input section
input_frame = tk.Frame(root, bg=CARD, padx=20, pady=15)
input_frame.pack(padx=25, fill="x")

tk.Label(
    input_frame,
    text="ADD PLAYER STATS",
    font=("Arial", 14, "bold"),
    bg=CARD,
    fg=WHITE
).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 15))


# Input labels and entries
fields = ["Player Name", "Points", "Rebounds", "Assists", "Steals"]
entries = []

for i, field in enumerate(fields):
    column = i % 3
    row = (i // 3) + 1

    tk.Label(
        input_frame,
        text=field,
        font=("Arial", 10),
        bg=CARD,
        fg=GRAY
    ).grid(row=row, column=column, sticky="w", padx=8)

    entry = tk.Entry(
        input_frame,
        font=("Arial", 12),
        bg="#29384D",
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat",
        width=22
    )
    entry.grid(row=row + 1, column=column, padx=8, pady=(5, 12), ipady=7)

    entries.append(entry)


# Add player function
def add_player():
    name = entries[0].get().strip()

    if name == "":
        messagebox.showerror("Error", "Please enter a player name.")
        return

    try:
        points = int(entries[1].get())
        rebounds = int(entries[2].get())
        assists = int(entries[3].get())
        steals = int(entries[4].get())

        if min(points, rebounds, assists, steals) < 0:
            messagebox.showerror("Error", "Stats cannot be negative.")
            return

    except ValueError:
        messagebox.showerror("Error", "Please enter valid whole numbers.")
        return

    player = {
        "name": name,
        "points": points,
        "rebounds": rebounds,
        "assists": assists,
        "steals": steals
    }

    players.append(player)

    table.insert(
        "",
        "end",
        values=(name, points, rebounds, assists, steals)
    )

    for entry in entries:
        entry.delete(0, tk.END)

    update_averages()


# Calculate averages
def update_averages():
    if len(players) == 0:
        return

    total_points = 0
    total_rebounds = 0
    total_assists = 0

    for player in players:
        total_points += player["points"]
        total_rebounds += player["rebounds"]
        total_assists += player["assists"]

    count = len(players)

    points_avg = total_points / count
    rebounds_avg = total_rebounds / count
    assists_avg = total_assists / count

    average_label.config(
        text=f"PTS: {points_avg:.1f}     REB: {rebounds_avg:.1f}     AST: {assists_avg:.1f}"
    )


# Find top scorer
def show_top_scorer():
    if len(players) == 0:
        messagebox.showinfo("Top Scorer", "No players have been added.")
        return

    top_player = players[0]

    for player in players:
        if player["points"] > top_player["points"]:
            top_player = player

    messagebox.showinfo(
        "Top Scorer",
        f"{top_player['name']}\n{top_player['points']} points"
    )


# Buttons
button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=15)

add_button = tk.Button(
    button_frame,
    text="ADD PLAYER",
    font=("Arial", 10, "bold"),
    bg=ORANGE,
    fg=BG,
    relief="flat",
    padx=20,
    pady=10,
    command=add_player,
    cursor="hand2"
)
add_button.grid(row=0, column=0, padx=10)

top_button = tk.Button(
    button_frame,
    text="TOP SCORER",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=WHITE,
    relief="flat",
    padx=20,
    pady=10,
    command=show_top_scorer,
    cursor="hand2"
)
top_button.grid(row=0, column=1, padx=10)


# Player table
table_frame = tk.Frame(root, bg=CARD, padx=15, pady=15)
table_frame.pack(padx=25, fill="both", expand=True)

tk.Label(
    table_frame,
    text="PLAYER LEADERBOARD",
    font=("Arial", 14, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(0, 12))


style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#29384D",
    foreground=WHITE,
    fieldbackground="#29384D",
    rowheight=30,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=ORANGE,
    foreground=BG,
    font=("Arial", 10, "bold")
)

table = ttk.Treeview(
    table_frame,
    columns=("Name", "Points", "Rebounds", "Assists", "Steals"),
    show="headings",
    height=7
)

for column in ("Name", "Points", "Rebounds", "Assists", "Steals"):
    table.heading(column, text=column)
    table.column(column, anchor="center", width=140)

table.pack(fill="both", expand=True)


# Average statistics
average_label = tk.Label(
    root,
    text="PTS: 0.0     REB: 0.0     AST: 0.0",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=ORANGE
)
average_label.pack(pady=15)


# Run application
root.mainloop()
