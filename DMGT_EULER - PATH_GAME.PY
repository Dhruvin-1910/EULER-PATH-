
import tkinter as tk
from tkinter import messagebox

# ==========================================
# EULER PATH CHALLENGE - SCROLLABLE GAME
# ==========================================

LEVELS = [
    {
        "name": "LEVEL 1 - EASY",
        "start": "B",
        "nodes": {
            "A": (110, 100),
            "B": (370, 100),
            "C": (110, 330),
            "D": (370, 330)
        },
        "edges": [
            ("A", "B"), ("A", "C"),
            ("B", "C"), ("B", "D"),
            ("C", "D")
        ]
    },
    {
        "name": "LEVEL 2 - MEDIUM",
        "start": "A",
        "nodes": {
            "A": (110, 200),
            "B": (230, 80),
            "C": (350, 200),
            "D": (350, 340),
            "E": (110, 340)
        },
        "edges": [
            ("A", "B"), ("B", "C"),
            ("C", "A"), ("C", "D"),
            ("D", "E"), ("E", "C")
        ]
    },
    {
        "name": "LEVEL 3 - HARD",
        "start": "C",
        "nodes": {
            "A": (80, 100),
            "B": (230, 70),
            "C": (230, 220),
            "D": (380, 100),
            "E": (380, 300),
            "F": (230, 370),
            "G": (80, 370)
        },
        "edges": [
            ("A", "B"), ("B", "C"),
            ("C", "A"), ("C", "D"),
            ("D", "E"), ("E", "C"),
            ("C", "F"), ("F", "G")
        ]
    }
]

# ==========================================
# GAME VARIABLES
# ==========================================

level_index = 0
current = ""
used_edges = []
route = []
score = 0
game_completed = False

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Euler Path Challenge - DMGT Project")
root.geometry("1100x850")
root.configure(bg="#101827")
root.resizable(True, True)

try:
    root.state("zoomed")
except tk.TclError:
    pass

# ==========================================
# SCROLLABLE INTERFACE
# ==========================================

main_container = tk.Frame(root, bg="#101827")
main_container.pack(fill="both", expand=True)

scroll_canvas = tk.Canvas(
    main_container,
    bg="#101827",
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    main_container,
    orient="vertical",
    command=scroll_canvas.yview
)

scroll_canvas.configure(
    yscrollcommand=scrollbar.set
)

scrollbar.pack(side="right", fill="y")
scroll_canvas.pack(side="left", fill="both", expand=True)

# Main content inside scrollable canvas

content_frame = tk.Frame(
    scroll_canvas,
    bg="#101827"
)

content_window = scroll_canvas.create_window(
    (0, 0),
    window=content_frame,
    anchor="n"
)

# Update scrolling area automatically

def update_scroll_region(event=None):
    scroll_canvas.configure(
        scrollregion=scroll_canvas.bbox("all")
    )

content_frame.bind(
    "<Configure>",
    update_scroll_region
)

def resize_content(event):
    scroll_canvas.itemconfigure(
        content_window,
        width=event.width
    )

scroll_canvas.bind(
    "<Configure>",
    resize_content
)

# Mouse wheel scrolling (Windows)

def mouse_scroll(event):
    scroll_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

def enable_scroll(event):
    scroll_canvas.bind_all(
        "<MouseWheel>",
        mouse_scroll
    )

def disable_scroll(event):
    scroll_canvas.unbind_all("<MouseWheel>")

scroll_canvas.bind("<Enter>", enable_scroll)
scroll_canvas.bind("<Leave>", disable_scroll)

# ==========================================
# TITLE
# ==========================================

tk.Label(
    content_frame,
    text="EULER PATH CHALLENGE",
    font=("Arial", 27, "bold"),
    bg="#101827",
    fg="#55D6FF"
).pack(pady=15)

tk.Label(
    content_frame,
    text="DMGT - Graph Theory Mathematical Game",
    font=("Arial", 13),
    bg="#101827",
    fg="#B8C9DF"
).pack(pady=5)

# ==========================================
# LEVEL INFORMATION
# ==========================================

level_label = tk.Label(
    content_frame,
    text="",
    font=("Arial", 20, "bold"),
    bg="#101827",
    fg="white"
)
level_label.pack(pady=8)

tk.Label(
    content_frame,
    text="Visit every edge exactly once!",
    font=("Arial", 13),
    bg="#101827",
    fg="#B8C9DF"
).pack(pady=5)

progress = tk.Label(
    content_frame,
    text="Edges Used: 0 / 5",
    font=("Arial", 16, "bold"),
    bg="#101827",
    fg="#55E6A5"
)
progress.pack(pady=8)

# ==========================================
# BUTTONS
# ==========================================

button_frame = tk.Frame(
    content_frame,
    bg="#101827"
)
button_frame.pack(pady=12)

def reset_game():
    load_level(level_index)

def next_level():
    if level_index < len(LEVELS) - 1:
        load_level(level_index + 1)

reset_button = tk.Button(
    button_frame,
    text="RESET LEVEL",
    font=("Arial", 12, "bold"),
    bg="#20B9E8",
    fg="black",
    width=16,
    height=2,
    command=reset_game
)
reset_button.grid(row=0, column=0, padx=10)

next_button = tk.Button(
    button_frame,
    text="NEXT LEVEL >>",
    font=("Arial", 12, "bold"),
    bg="#24D18C",
    fg="black",
    width=16,
    height=2,
    command=next_level
)
next_button.grid(row=0, column=1, padx=10)

next_button.grid_remove()

# ==========================================
# GRAPH CANVAS
# ==========================================

graph_canvas = tk.Canvas(
    content_frame,
    width=500,
    height=440,
    bg="#1D2A3D",
    highlightthickness=0
)
graph_canvas.pack(pady=15)

# ==========================================
# ROUTE DISPLAY
# ==========================================

route_label = tk.Label(
    content_frame,
    text="Route:",
    font=("Arial", 14, "bold"),
    bg="#101827",
    fg="white"
)
route_label.pack(pady=5)

# ==========================================
# STATUS
# ==========================================

status = tk.Label(
    content_frame,
    text="Start the Game!",
    font=("Arial", 15, "bold"),
    bg="#101827",
    fg="#55D6FF"
)
status.pack(pady=8)

# ==========================================
# SCORE
# ==========================================

score_label = tk.Label(
    content_frame,
    text="Total Score: 0",
    font=("Arial", 14, "bold"),
    bg="#101827",
    fg="#FFD166"
)
score_label.pack(pady=8)

# ==========================================
# GAME FUNCTIONS
# ==========================================

def edge_key(a, b):
    return tuple(sorted((a, b)))

# ==========================================
# LOAD LEVEL
# ==========================================

def load_level(index):

    global level_index
    global current
    global used_edges
    global route
    global game_completed

    if index >= len(LEVELS):
        return

    level_index = index
    data = LEVELS[level_index]

    current = data["start"]
    used_edges = []
    route = [current]
    game_completed = False

    level_label.config(text=data["name"])

    next_button.grid_remove()

    status.config(
        text="Start the Game!",
        fg="#55D6FF"
    )

    draw_graph()
    update_display()

    # Return view to top when a new level starts
    scroll_canvas.yview_moveto(0)

# ==========================================
# DRAW GRAPH
# ==========================================

def draw_graph():

    graph_canvas.delete("all")

    data = LEVELS[level_index]

    # Draw edges

    for a, b in data["edges"]:

        x1, y1 = data["nodes"][a]
        x2, y2 = data["nodes"][b]

        key = edge_key(a, b)

        color = (
            "#24D18C"
            if key in used_edges
            else "#AAB8CC"
        )

        graph_canvas.create_line(
            x1, y1, x2, y2,
            fill=color,
            width=6
        )

    # Draw vertices

    for name, (x, y) in data["nodes"].items():

        color = (
            "#20B9E8"
            if name == current
            else "#2878D0"
        )

        graph_canvas.create_oval(
            x-25, y-25,
            x+25, y+25,
            fill=color,
            outline="white",
            width=3,
            tags=("node_" + name,)
        )

        graph_canvas.create_text(
            x, y,
            text=name,
            fill="white",
            font=("Arial", 17, "bold")
        )

        graph_canvas.tag_bind(
            "node_" + name,
            "<Button-1>",
            lambda event, n=name: move(n)
        )

# ==========================================
# MOVE FUNCTION
# ==========================================

def move(next_node):

    global current
    global game_completed
    global score

    if game_completed:
        return

    data = LEVELS[level_index]

    key = edge_key(current, next_node)

    # Check connection

    connected = any(
        edge_key(a, b) == key
        for a, b in data["edges"]
    )

    if not connected:

        status.config(
            text="INVALID MOVE! NO CONNECTION.",
            fg="#FF7676"
        )
        return

    # Check repeated edge

    if key in used_edges:

        status.config(
            text="EDGE ALREADY USED!",
            fg="#FF7676"
        )
        return

    # Valid move

    used_edges.append(key)
    current = next_node
    route.append(next_node)

    draw_graph()
    update_display()

    # Check completion

    if len(used_edges) == len(data["edges"]):

        game_completed = True
        score += 100

        update_display()

        if level_index == len(LEVELS) - 1:

            status.config(
                text="ALL LEVELS COMPLETED!",
                fg="#24D18C"
            )

            messagebox.showinfo(
                "Game Completed",
                f"Congratulations!\n\n"
                f"You completed all 3 levels!\n"
                f"Final Score: {score}"
            )

        else:

            status.config(
                text="LEVEL COMPLETED! WELL DONE!",
                fg="#24D18C"
            )

            next_button.grid(
                row=0,
                column=1,
                padx=10
            )

            messagebox.showinfo(
                "Level Completed",
                f"{data['name']} completed!\n\n"
                f"You earned 100 points!\n"
                f"Click NEXT LEVEL to continue."
            )

# ==========================================
# UPDATE DISPLAY
# ==========================================

def update_display():

    data = LEVELS[level_index]

    total = len(data["edges"])

    progress.config(
        text=f"Edges Used: {len(used_edges)} / {total}"
    )

    route_label.config(
        text="Route: " + " → ".join(route)
    )

    score_label.config(
        text=f"Total Score: {score}"
    )

# ==========================================
# START GAME
# ==========================================

load_level(0)

root.mainloop()
