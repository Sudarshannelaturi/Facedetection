import random
import tkinter as tk
from tkinter import messagebox, simpledialog

try:
    import kociemba
except ImportError:
    kociemba = None

FACE_NAMES = ["U", "R", "F", "D", "L", "B"]

COLORS = {
    "U": "#FFFFFF",  # white
    "R": "#FF0000",  # red
    "F": "#00AA00",  # green
    "D": "#FFFF00",  # yellow
    "L": "#FFA500",  # orange
    "B": "#0000FF",  # blue
}

TEXT_COLORS = {
    "U": "black",
    "R": "white",
    "F": "white",
    "D": "black",
    "L": "black",
    "B": "white",
}


class Cube:
    def __init__(self):
        self.reset()

    def reset(self):
        self.faces = {face: [face] * 9 for face in FACE_NAMES}

    def copy(self):
        c = Cube()
        c.faces = {f: self.faces[f][:] for f in FACE_NAMES}
        return c

    def rotate_face_cw(self, face):
        old = self.faces[face][:]
        self.faces[face] = [
            old[6], old[3], old[0],
            old[7], old[4], old[1],
            old[8], old[5], old[2],
        ]

    def cycle_edges(self, positions):
        temp = [self.faces[positions[-1][0]][i] for i in positions[-1][1]]
        for idx in range(len(positions) - 1, 0, -1):
            src_face, src_idx = positions[idx - 1]
            dst_face, dst_idx = positions[idx]
            vals = [self.faces[src_face][i] for i in src_idx]
            for j, di in enumerate(dst_idx):
                self.faces[dst_face][di] = vals[j]

        first_face, first_idx = positions[0]
        for j, di in enumerate(first_idx):
            self.faces[first_face][di] = temp[j]

    def move_U(self):
        self.rotate_face_cw("U")
        self.cycle_edges([
            ("F", [0, 1, 2]),
            ("R", [0, 1, 2]),
            ("B", [0, 1, 2]),
            ("L", [0, 1, 2]),
        ])

    def move_D(self):
        self.rotate_face_cw("D")
        self.cycle_edges([
            ("F", [6, 7, 8]),
            ("L", [6, 7, 8]),
            ("B", [6, 7, 8]),
            ("R", [6, 7, 8]),
        ])

    def move_F(self):
        self.rotate_face_cw("F")
        temp = [self.faces["U"][6], self.faces["U"][7], self.faces["U"][8]]
        self.faces["U"][6], self.faces["U"][7], self.faces["U"][8] = \
            self.faces["L"][8], self.faces["L"][5], self.faces["L"][2]
        self.faces["L"][2], self.faces["L"][5], self.faces["L"][8] = \
            self.faces["D"][0], self.faces["D"][1], self.faces["D"][2]
        self.faces["D"][0], self.faces["D"][1], self.faces["D"][2] = \
            self.faces["R"][6], self.faces["R"][3], self.faces["R"][0]
        self.faces["R"][0], self.faces["R"][3], self.faces["R"][6] = temp[0], temp[1], temp[2]

    def move_B(self):
        self.rotate_face_cw("B")
        temp = [self.faces["U"][0], self.faces["U"][1], self.faces["U"][2]]
        self.faces["U"][0], self.faces["U"][1], self.faces["U"][2] = \
            self.faces["R"][2], self.faces["R"][5], self.faces["R"][8]
        self.faces["R"][2], self.faces["R"][5], self.faces["R"][8] = \
            self.faces["D"][8], self.faces["D"][7], self.faces["D"][6]
        self.faces["D"][6], self.faces["D"][7], self.faces["D"][8] = \
            self.faces["L"][0], self.faces["L"][3], self.faces["L"][6]
        self.faces["L"][0], self.faces["L"][3], self.faces["L"][6] = temp[2], temp[1], temp[0]

    def move_R(self):
        self.rotate_face_cw("R")
        temp = [self.faces["U"][2], self.faces["U"][5], self.faces["U"][8]]
        self.faces["U"][2], self.faces["U"][5], self.faces["U"][8] = \
            self.faces["F"][2], self.faces["F"][5], self.faces["F"][8]
        self.faces["F"][2], self.faces["F"][5], self.faces["F"][8] = \
            self.faces["D"][2], self.faces["D"][5], self.faces["D"][8]
        self.faces["D"][2], self.faces["D"][5], self.faces["D"][8] = \
            self.faces["B"][6], self.faces["B"][3], self.faces["B"][0]
        self.faces["B"][0], self.faces["B"][3], self.faces["B"][6] = temp[2], temp[1], temp[0]

    def move_L(self):
        self.rotate_face_cw("L")
        temp = [self.faces["U"][0], self.faces["U"][3], self.faces["U"][6]]
        self.faces["U"][0], self.faces["U"][3], self.faces["U"][6] = \
            self.faces["B"][8], self.faces["B"][5], self.faces["B"][2]
        self.faces["B"][2], self.faces["B"][5], self.faces["B"][8] = \
            self.faces["D"][6], self.faces["D"][3], self.faces["D"][0]
        self.faces["D"][0], self.faces["D"][3], self.faces["D"][6] = \
            self.faces["F"][0], self.faces["F"][3], self.faces["F"][6]
        self.faces["F"][0], self.faces["F"][3], self.faces["F"][6] = temp[0], temp[1], temp[2]

    def apply_move(self, move):
        move = move.strip()
        if not move:
            return

        base = move[0]
        suffix = move[1:] if len(move) > 1 else ""

        if base not in "URFDLB":
            raise ValueError(f"Invalid move: {move}")

        turns = 1
        if suffix == "2":
            turns = 2
        elif suffix == "'":
            turns = 3
        elif suffix == "":
            turns = 1
        else:
            raise ValueError(f"Invalid move: {move}")

        for _ in range(turns):
            getattr(self, f"move_{base}")()

    def apply_algorithm(self, alg):
        if not alg.strip():
            return
        for token in alg.split():
            self.apply_move(token)

    def random_scramble(self, n=20):
        moves = ["U", "D", "L", "R", "F", "B"]
        suffixes = ["", "'", "2"]
        scramble = []
        last = None

        for _ in range(n):
            candidates = [m for m in moves if m != last]
            m = random.choice(candidates)
            last = m
            scramble.append(m + random.choice(suffixes))

        alg = " ".join(scramble)
        self.apply_algorithm(alg)
        return alg

    def is_solved(self):
        return all(len(set(self.faces[f])) == 1 for f in FACE_NAMES)

    def to_kociemba_string(self):
        return "".join("".join(self.faces[f]) for f in ["U", "R", "F", "D", "L", "B"])
    
    def validate_for_kociemba(self):
        cube_string = self.to_kociemba_string()

        if len(cube_string) != 54:
            return False, f"Cube string length is {len(cube_string)}, expected 54"

        counts = {ch: cube_string.count(ch) for ch in "URFDLB"}
        for ch, cnt in counts.items():
            if cnt != 9:
                return False, f"Face {ch} appears {cnt} times instead of 9"

        return True, cube_string

class CubeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rubik's Cube Solver")

        self.cube = Cube()
        self.sticker_size = 38
        self.padding = 4

        self.history = []
        self.info_var = tk.StringVar(value="Ready")

        self.build_ui()
        self.draw_cube()

    def build_ui(self):
        main = tk.Frame(self.root)
        main.pack(padx=10, pady=10)

        self.canvas = tk.Canvas(main, width=520, height=390, bg="#DDDDDD")
        self.canvas.grid(row=0, column=0, columnspan=8, pady=(0, 10))

        move_buttons = [
            "U", "U'", "U2",
            "R", "R'", "R2",
            "F", "F'", "F2",
            "D", "D'", "D2",
            "L", "L'", "L2",
            "B", "B'", "B2",
        ]

        r = 1
        c = 0
        for mv in move_buttons:
            tk.Button(
                main,
                text=mv,
                width=5,
                command=lambda m=mv: self.do_move(m)
            ).grid(row=r, column=c, padx=2, pady=2)

            c += 1
            if c == 6:
                c = 0
                r += 1

        action_row = r + 1

        tk.Button(main, text="Reset", width=10, command=self.reset_cube).grid(row=action_row, column=0, padx=2, pady=6)
        tk.Button(main, text="Scramble", width=10, command=self.scramble_cube).grid(row=action_row, column=1, padx=2, pady=6)
        tk.Button(main, text="Solve", width=10, command=self.solve_cube).grid(row=action_row, column=2, padx=2, pady=6)
        tk.Button(main, text="Apply Alg", width=10, command=self.apply_algorithm_prompt).grid(row=action_row, column=3, padx=2, pady=6)
        tk.Button(main, text="Undo", width=10, command=self.undo).grid(row=action_row, column=4, padx=2, pady=6)

        tk.Label(
            main,
            textvariable=self.info_var,
            anchor="w",
            justify="left",
            fg="blue"
        ).grid(row=action_row + 1, column=0, columnspan=8, sticky="w", pady=(6, 0))

    def save_history(self):
        self.history.append(self.cube.copy())
        if len(self.history) > 200:
            self.history.pop(0)

    def undo(self):
        if self.history:
            self.cube = self.history.pop()
            self.info_var.set("Undo complete")
            self.draw_cube()
        else:
            self.info_var.set("Nothing to undo")

    def do_move(self, move):
        try:
            self.save_history()
            self.cube.apply_move(move)
            self.info_var.set(f"Applied move: {move}")
            self.draw_cube()
        except Exception as e:
            messagebox.showerror("Move error", str(e))

    def reset_cube(self):
        self.save_history()
        self.cube.reset()
        self.info_var.set("Cube reset")
        self.draw_cube()

    def scramble_cube(self):
        self.save_history()
        alg = self.cube.random_scramble(20)
        self.info_var.set(f"Scramble: {alg}")
        self.draw_cube()

    def apply_algorithm_prompt(self):
        alg = simpledialog.askstring(
            "Apply Algorithm",
            "Enter algorithm, e.g.\nR U R' U'\n\nSupported moves: U D L R F B with optional ' or 2"
        )

        if alg:
            try:
                self.save_history()
                self.cube.apply_algorithm(alg)
                self.info_var.set(f"Applied: {alg}")
                self.draw_cube()
            except Exception as e:
                messagebox.showerror("Algorithm Error", str(e))

    # def solve_cube(self):
    #     if kociemba is None:
    #         messagebox.showerror(
    #             "Missing Package",
    #             "The kociemba package is not installed.\n\nRun:\npip install kociemba"
    #         )
    #         return
    def solve_cube(self):

        if kociemba is None:
            messagebox.showerror(
            "Missing Package",
            "The kociemba package is not installed.\n\nRun:\npip install kociemba"
            )
            return

        ok, result = self.cube.validate_for_kociemba()
        if not ok:
            messagebox.showerror("Invalid Cube", result)
            return

        cube_string = result
        print("Cube string:", cube_string)
        print("Length:", len(cube_string))
        print({ch: cube_string.count(ch) for ch in "URFDLB"})

        try:
            solution = kociemba.solve(cube_string)
            self.info_var.set(f"Solution: {solution}")

            apply_now = messagebox.askyesno(
                "Solution Found",
                f"Solution:\n\n{solution}\n\nApply it now?"
            )
            if apply_now:
                self.save_history()
                self.cube.apply_algorithm(solution)
                self.draw_cube()

        except Exception as e:
            messagebox.showerror(
                "Solve Error",
                f"Could not solve this cube state.\n\n{e}\n\nIf you manually edited logic, the cube may be in an invalid state."
            )

    def draw_face(self, face, start_x, start_y):
        s = self.sticker_size
        p = self.padding

        for i in range(9):
            row = i // 3
            col = i % 3
            x1 = start_x + col * (s + p)
            y1 = start_y + row * (s + p)
            x2 = x1 + s
            y2 = y1 + s

            val = self.cube.faces[face][i]
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=COLORS[val],
                outline="black",
                width=2
            )
            self.canvas.create_text(
                (x1 + x2) / 2,
                (y1 + y2) / 2,
                text=val,
                fill=TEXT_COLORS[val],
                font=("Arial", 12, "bold")
            )

        self.canvas.create_text(
            start_x + 1.5 * (s + p),
            start_y - 15,
            text=face,
            font=("Arial", 12, "bold")
        )

    def draw_cube(self):
        self.canvas.delete("all")

        s = self.sticker_size
        p = self.padding
        face_w = 3 * s + 2 * p
        face_h = 3 * s + 2 * p

        origin_x = 30
        origin_y = 30

        positions = {
            "U": (origin_x + face_w, origin_y),
            "L": (origin_x, origin_y + face_h),
            "F": (origin_x + face_w, origin_y + face_h),
            "R": (origin_x + 2 * face_w, origin_y + face_h),
            "B": (origin_x + 3 * face_w, origin_y + face_h),
            "D": (origin_x + face_w, origin_y + 2 * face_h),
        }

        for face, (x, y) in positions.items():
            self.draw_face(face, x, y)

        solved_text = "Solved" if self.cube.is_solved() else "Not solved"
        self.canvas.create_text(
            430, 350,
            text=solved_text,
            font=("Arial", 16, "bold"),
            fill="darkgreen" if self.cube.is_solved() else "darkred"
        )

def test_moves():
    tests = ["U", "D", "L", "R", "F", "B"]

    for mv in tests:
        cube = Cube()
        before = cube.to_kociemba_string()
        cube.apply_move(mv)
        cube.apply_move(mv + "'")
        after = cube.to_kociemba_string()

        print(mv, "->", "OK" if before == after else "BROKEN")

# run the test first
test_moves()

def inverse_move(move):
    if move.endswith("'"):
        return move[0]
    elif move.endswith("2"):
        return move
    else:
        return move + "'"


def inverse_alg(alg):
    parts = alg.split()
    return " ".join(inverse_move(m) for m in reversed(parts))


def test_scramble_inverse():
    cube = Cube()
    scramble = cube.random_scramble(20)
    after_scramble = cube.to_kociemba_string()

    inv = inverse_alg(scramble)
    cube.apply_algorithm(inv)
    after_inverse = cube.to_kociemba_string()

    print("Scramble:", scramble)
    print("Inverse :", inv)
    print("Solved again:", after_inverse == "UUUUUUUUURRRRRRRRRFFFFFFFFFDDDDDDDDDLLLLLLLLLBBBBBBBBB")
    print("After scramble:", after_scramble)

test_scramble_inverse()

if __name__ == "__main__":
    root = tk.Tk()
    app = CubeApp(root)
    root.mainloop()