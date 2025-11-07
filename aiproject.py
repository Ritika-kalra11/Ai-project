
import tkinter as tk
from tkinter import messagebox
import heapq
import time
import random

# ----------------------------
# BASIC SETTINGS
# ----------------------------
GRID_SIZE = 10     # 10x10 grid
CELL_SIZE = 40     # pixel size of each cell

# ----------------------------
# HEURISTIC FUNCTION (Manhattan distance)
# ----------------------------
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ----------------------------
# A* ALGORITHM
# ----------------------------
def a_star(grid, start, goal, canvas, rects):
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            return reconstruct_path(came_from, current)

        # Mark explored cells
        if current != start:
            canvas.itemconfig(rects[current], fill="lightblue")
            canvas.update()
            time.sleep(0.03)

        for nx, ny in get_neighbors(current):
            if not (0 <= nx < GRID_SIZE and 0 <= ny < GRID_SIZE):
                continue
            if grid[nx][ny] == 1:  # Blocked cell
                continue

            new_cost = g_score[current] + 1
            if new_cost < g_score.get((nx, ny), float('inf')):
                came_from[(nx, ny)] = current
                g_score[(nx, ny)] = new_cost
                priority = new_cost + heuristic((nx, ny), goal)
                heapq.heappush(open_set, (priority, (nx, ny)))

    return None

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------
def get_neighbors(pos):
    x, y = pos
    return [(x+1,y), (x-1,y), (x,y+1), (x,y-1)]

def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1]

# ----------------------------
# GUI APPLICATION
# ----------------------------
class AStarApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Smart Maze Solver")

        self.canvas = tk.Canvas(master, width=GRID_SIZE*CELL_SIZE, height=GRID_SIZE*CELL_SIZE)
        self.canvas.pack()

        # 0 = free road, 1 = wall
        self.grid = [[random.choice([0, 0, 0, 1]) for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.rects = {}

        self.start = None
        self.goal = None

        self.draw_grid()

        self.canvas.bind("<Button-1>", self.set_point)
        tk.Button(master, text="Find Path", command=self.find_path, bg="green", fg="white").pack(pady=5)
        tk.Button(master, text="Reset", command=self.reset, bg="red", fg="white").pack()

    def draw_grid(self):
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                color = "white" if self.grid[i][j] == 0 else "black"
                rect = self.canvas.create_rectangle(j*CELL_SIZE, i*CELL_SIZE,
                                                    (j+1)*CELL_SIZE, (i+1)*CELL_SIZE,
                                                    fill=color, outline="gray")
                self.rects[(i, j)] = rect

    def set_point(self, event):
        i, j = event.y // CELL_SIZE, event.x // CELL_SIZE
        if self.start is None:
            self.start = (i, j)
            self.canvas.itemconfig(self.rects[(i, j)], fill="green")
        elif self.goal is None:
            self.goal = (i, j)
            self.canvas.itemconfig(self.rects[(i, j)], fill="red")

    def find_path(self):
        if not self.start or not self.goal:
            messagebox.showerror("Error", "Select Start (Green) and Goal (Red) first!")
            return

        path = a_star(self.grid, self.start, self.goal, self.canvas, self.rects)
        if path:
            for (x, y) in path:
                if (x, y) not in [self.start, self.goal]:
                    self.canvas.itemconfig(self.rects[(x, y)], fill="yellow")
                    self.canvas.update()
                    time.sleep(0.03)
            messagebox.showinfo("Success", f"Path found! Steps: {len(path)}")
        else:
            messagebox.showwarning("No Path", "No route found!")

    def reset(self):
        self.canvas.delete("all")
        self.grid = [[random.choice([0, 0, 0, 1]) for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.start = None
        self.goal = None
        self.rects.clear()
        self.draw_grid()

# ----------------------------
# RUN APP
# ----------------------------
root = tk.Tk()
app = AStarApp(root)
root.mainloop()

