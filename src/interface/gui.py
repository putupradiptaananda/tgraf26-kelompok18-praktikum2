"""Interface Knight's Tour"""

import math
import tkinter as tk
from tkinter import ttk

from src.algo.knightsTour import initKT

N = 8
CELL = 60


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Knight's Tour")
        self.mode = tk.StringVar(value="open")
        self.row = tk.StringVar(value="0")
        self.col = tk.StringVar(value="0")
        self.info = tk.StringVar(value="Klik kotak / isi koordinat 0-7, lalu Jalankan.")

        top = ttk.Frame(root, padding=8)
        top.pack()
        ttk.Radiobutton(top, text="Open", variable=self.mode, value="open").grid(row=0, column=0)
        ttk.Radiobutton(top, text="Closed", variable=self.mode, value="closed").grid(row=0, column=1)
        ttk.Label(top, text="Baris:").grid(row=0, column=2, padx=(12, 2))
        ttk.Entry(top, textvariable=self.row, width=4).grid(row=0, column=3)
        ttk.Label(top, text="Kolom:").grid(row=0, column=4, padx=(6, 2))
        ttk.Entry(top, textvariable=self.col, width=4).grid(row=0, column=5)
        ttk.Button(top, text="Jalankan", command=self.run).grid(row=0, column=6, padx=(12, 2))
        ttk.Button(top, text="Reset", command=self.reset).grid(row=0, column=7, padx=(2, 0))

        self.canvas = tk.Canvas(root, width=N * CELL, height=N * CELL)
        self.canvas.pack(padx=8)
        self.canvas.bind("<Button-1>", self.click)
        ttk.Label(root, textvariable=self.info, wraplength=N * CELL).pack(
            padx=8, pady=(4, 8), anchor="w"
        )
        self.draw(None)

    def click(self, event):
        col, row = event.x // CELL, event.y // CELL
        if 0 <= row < N and 0 <= col < N:
            self.row.set(str(row))
            self.col.set(str(col))
            self.info.set(f"Titik awal ({row}, {col}) dipilih.")
            self.draw(None)

    def tour(self, row, col, is_closed=False):
        matrix = initKT(row, col, is_closed)
        if not matrix:
            return None
        return {
            value: (r, c)
            for r, line in enumerate(matrix)
            for c, value in enumerate(line)
        }

    def run(self):
        try:
            row, col = int(self.row.get()), int(self.col.get())
            if not (0 <= row < N and 0 <= col < N):
                raise ValueError
        except ValueError:
            self.show(None, "Koordinat harus bilangan 0-7.")
            return
        cells = self.tour(row, col, self.mode.get() == "closed")
        if cells is None:
            self.show(None, "Rute tidak ditemukan dari titik ini.")
        else:
            self.show(cells, f"Selesai dari ({row}, {col}). Kotak 0 = awal, 63 = akhir.")

    def reset(self):
        self.mode.set("open")
        self.row.set("0")
        self.col.set("0")
        self.show(None, "Klik kotak / isi koordinat 0-7, lalu Jalankan.")

    def show(self, cells, message):
        self.info.set(message)
        self.draw(cells)

    def draw(self, cells):
        canvas = self.canvas
        canvas.delete("all")
        for row in range(N):
            for col in range(N):
                x, y = col * CELL, row * CELL
                canvas.create_rectangle(
                    x, y, x + CELL, y + CELL,
                    fill="#f0d9b5" if (row + col) % 2 == 0 else "#b58863",
                    outline="",
                )
        if cells:
            pairs = [(cells[s], cells[s + 1]) for s in range(N * N - 1)]
            if self.mode.get() == "closed":
                pairs.append((cells[N * N - 1], cells[0]))
            for a, b in pairs:
                x1, y1 = a[1] * CELL + CELL / 2, a[0] * CELL + CELL / 2
                x2, y2 = b[1] * CELL + CELL / 2, b[0] * CELL + CELL / 2
                canvas.create_line(x1, y1, x2, y2, fill="#2f4f6f", width=2)
                dx, dy = x2 - x1, y2 - y1
                distance = math.hypot(dx, dy)
                ux, uy = dx / distance, dy / distance
                tip_x = x2 - ux * (CELL / 2 - 4)
                tip_y = y2 - uy * (CELL / 2 - 4)
                canvas.create_line(
                    tip_x - ux * 10, tip_y - uy * 10, tip_x, tip_y,
                    fill="#2f4f6f", width=2, arrow=tk.LAST, arrowshape=(7, 9, 3),
                )

            for (row, col), step in {pos: number for number, pos in cells.items()}.items():
                x, y = col * CELL + CELL / 2, row * CELL + CELL / 2
                canvas.create_oval(x - 11, y - 11, x + 11, y + 11, fill="#ffffff", outline="")
                canvas.create_text(x, y, text=str(step), font=("Segoe UI", 9, "bold"))
                if step in (0, N * N - 1):
                    canvas.create_oval(
                        x - CELL / 2 + 3, y - CELL / 2 + 3,
                        x + CELL / 2 - 3, y + CELL / 2 - 3,
                        outline="#2e8b57" if step == 0 else "#c94f4f", width=3,
                    )

        try:
            row, col = int(self.row.get()), int(self.col.get())
        except ValueError:
            row, col = -1, -1
        if 0 <= row < N and 0 <= col < N:
            x, y = col * CELL, row * CELL
            canvas.create_rectangle(
                x + 2, y + 2, x + CELL - 2, y + CELL - 2,
                outline="#ffcf33", width=3,
            )


def start_interface():
    root = tk.Tk()
    root.resizable(False, False)
    App(root)
    root.mainloop()
