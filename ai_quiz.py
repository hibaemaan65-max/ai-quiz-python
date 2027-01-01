"""AI Quiz desktop app. Uses only Python's standard library."""
import os
import random
import tkinter as tk

BG, CARD, HOVER = "#080a20", "#151540", "#2a2a6e"
WHITE, LILAC, CYAN = "#ffffff", "#c4b5fd", "#5ee7f2"
GREEN, RED = "#15803d", "#b91c1c"
ROUND = 10

LEVELS = {
    "Easy": [
        ("What does AI stand for?", "Artificial Intelligence", "Automatic Internet", "Applied Information", "Audio Interface"),
        ("Which task can generative AI do?", "Write a poem from a prompt", "Charge your phone", "Repair a screen", "Boost your Wi-Fi"),
        ("What does a chatbot do?", "Replies to messages", "Cools the processor", "Cleans the keyboard", "Extends battery life"),
        ("Which is a voice assistant?", "Siri", "Excel", "Photoshop", "Notepad"),
        ("What does machine learning learn from?", "Data", "Electricity", "Screen size", "Keyboard shortcuts"),
        ("In AI, what is a prompt?", "An instruction given to the AI", "A computer chip", "A type of virus", "A charging cable"),
        ("Which language is very popular for AI?", "Python", "HTML", "CSS", "Markdown"),
        ("What should you do with AI answers?", "Check important facts", "Always trust them", "Never read them", "Print them all"),
        ("Recommending videos you may like uses...", "A recommendation system", "A firewall", "A compiler", "A scanner"),
        ("Which is an example of computer vision?", "Spotting faces in photos", "Playing an MP3", "Saving a file", "Printing a page"),
    ],
    "Intermediate": [
        ("What is training data?", "Examples a model learns from", "A gym schedule", "The app's icon", "A computer's power supply"),
        ("Which learning uses labelled examples?", "Supervised learning", "Unsupervised learning", "Random guessing", "Defragmenting"),
        ("Which is inspired by the brain?", "Neural network", "Spreadsheet", "Router", "Hard drive"),
        ("AI confidently states something false. This is a...", "Hallucination", "Firewall", "Download", "Backup"),
        ("What is NLP about?", "Understanding human language", "Building hardware", "Editing videos only", "Wiring networks"),
        ("Bias in AI often comes from...", "Unbalanced training data", "A dim screen", "Slow typing", "A long cable"),
        ("Which learning uses rewards?", "Reinforcement learning", "Supervised learning", "Clustering", "Data entry"),
        ("What is a deepfake?", "Fake media made with AI", "A deep sea robot", "A hidden folder", "A slow network"),
        ("What is a chatbot like Claude built on?", "Large language model", "Calculator chip", "Web browser", "Printer driver"),
        ("Testing data is used to...", "Check how well a model works", "Cool the computer", "Design the logo", "Speed up typing"),
    ],
    "Advanced": [
        ("What is overfitting?", "Memorising training data too closely", "Using a big screen", "Charging too long", "Deleting all data"),
        ("Which Python library is used for machine learning?", "scikit-learn", "turtle", "calendar", "zipfile"),
        ("What does GPU help with in AI?", "Fast calculations", "Typing words", "Playing alarms", "Holding paper"),
        ("Which method adjusts weights using error gradients?", "Gradient descent", "Bubble sort", "Hashing", "Caching"),
        ("What is a token in a language model?", "A piece of text", "A login password", "A GPU core", "A database table"),
        ("Which architecture do modern LLMs mostly use?", "Transformer", "Decision tree", "Linear regression", "K-means"),
        ("Which algorithm groups unlabelled data?", "K-means", "Logistic regression", "Linear regression", "Naive Bayes"),
        ("What does RAG add to a language model?", "Retrieved documents", "More screen pixels", "A faster keyboard", "Extra battery"),
        ("What does an activation function add?", "Non-linearity", "More storage", "Internet access", "Data labels"),
        ("Precision measures how many...", "Predicted positives are correct", "Actual positives are found", "Rows have missing data", "Layers a model has"),
    ],
}

W, H = 611, 608
FONT = "Segoe UI"


class Quiz:
    def __init__(self, root):
        self.root = root
        root.title("AI Quiz")
        root.attributes("-fullscreen", True)
        root.bind("<Escape>", lambda _event: root.destroy())
        sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
        self.k = min(sw / W, sh / H)
        self.ox, self.oy = (sw - W * self.k) / 2, (sh - H * self.k) / 2
        self.size = sw, sh
        self.c = tk.Canvas(root, width=sw, height=sh, highlightthickness=0)
        self.c.pack(fill="both", expand=True)
        self.bg = self.background((10, 3, 22), [
            (20, 0, 300, (95, 20, 170)),
            (0, 330, 190, (75, 0, 140)),
            (590, 170, 220, (40, 10, 90)),
        ])
        root.bind("<Key>", self.key)
        self.best = dict.fromkeys(LEVELS, 0)
        self.level, self.timer, self.locked = "Easy", None, True
        self.navy = self.background((5, 18, 40), [
            (420, 150, 330, (10, 55, 95)),
            (80, 120, 220, (8, 30, 70)),
        ])
        self.home()

    def home(self):
        c, cyan = self.c, "#4ee6f0"
        c.delete("all")
        c.create_image(0, 0, image=self.navy, anchor="nw", tags="back")
        c.create_line(611, 40, 530, 40, 490, 75, fill="#1c7f92", width=3)
        c.create_oval(480, 66, 500, 86, outline=cyan, width=3)
        c.create_line(0, 375, 25, 375, 48, 340, fill="#1c7f92", width=3)
        self.head()
        for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
            self.text(45 + dx, 45 + dy, "AI Quiz", 82, "#3b6ea8")
        self.text(45, 45, "AI Quiz", 82)
        self.text(48, 160, "Choose your level", 20, "#b9d6ee")
        notes = ("AI basics and everyday uses.", "How machines learn from data.", "Models, algorithms and metrics.")
        for i, (name, note) in enumerate(zip(LEVELS, notes)):
            y, tag = 208 + i * 105, f"level{i}"
            self.box(45, y, 343, y + 90, "#04101f", "#cfe8ff", r=22, tag=(tag, f"edge{i}"))
            self.text(75, y + 14, name, 21, cyan, True, tag=tag)
            self.text(75, y + 48, note, 14, tag=tag)
            c.tag_bind(tag, "<Button-1>", lambda _event, n=name: self.start(n))
            c.tag_bind(tag, "<Enter>", lambda _event, n=i: c.itemconfig(f"edge{n}", fill="#123a5c"))
            c.tag_bind(tag, "<Leave>", lambda _event, n=i: c.itemconfig(f"edge{n}", fill="#04101f"))
        c.create_rectangle(0, 525, W, H, fill="#04101f", outline="#cfe8ff")
        self.text(45, 545, "10 questions per level\n15 seconds each", 15)
        self.text(566, 545, "\n".join(f"{n}: best {v}/10" for n, v in self.best.items()), 13, cyan, anchor="ne")
        self.fit()

    def head(self):
        """Show robot.png if beside this file; otherwise draw a robot."""
        c = self.c
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
        if os.path.exists(path):
            img = tk.PhotoImage(file=path)
            step = max(1, -(-img.width() // int(265 * self.k)), -(-img.height() // int(485 * self.k)))
            self.photo = img.subsample(step)
            c.create_image(W, 525, image=self.photo, anchor="se")
            return
        cyan, cx = "#4ee6f0", 480

        def oval(x, y, rx, ry, fill, outline="", width=1):
            c.create_oval(x - rx, y - ry, x + rx, y + ry, fill=fill, outline=outline, width=width)

        for radius, colour in ((130, "#08203c"), (108, "#0a2a4a")):
            oval(cx, 245, radius, radius, "", colour, 10)
        self.box(385, 370, 575, 530, "#9fb0c6", r=60)
        self.box(392, 370, 560, 530, "#dce6f2", r=55)
        oval(cx, 435, 30, 30, "#07264a", cyan, 3)
        oval(cx, 435, 13, 13, cyan)
        for y in (335, 350, 365):
            self.box(450, y, 510, y + 12, "#66788f", r=5)
        c.create_line(cx, 165, cx, 120, fill="#9fb0c6", width=6)
        oval(cx, 115, 11, 11, cyan, "#bff8ff", 3)
        for x in (375, 585):
            oval(x, 250, 22, 38, "#8296ae")
            oval(x, 250, 10, 22, cyan)
        self.box(378, 158, 582, 340, "#aebdd0", r=75)
        self.box(380, 158, 570, 332, "#eef4fb", r=70)
        self.box(400, 195, 555, 305, "#061a33", cyan, r=45)
        for x in (440, 515):
            oval(x, 240, 17, 20, "#0e5f7a")
            oval(x, 240, 11, 14, cyan)
            oval(x - 4, 234, 4, 4, "#ffffff")
        c.create_arc(453, 245, 503, 288, start=210, extent=120, style="arc", outline=cyan, width=4)
        c.create_arc(398, 170, 500, 250, start=95, extent=60, style="arc", outline="#ffffff", width=6)

    def button(self, y, label, command):
        tag = f"button{y}"
        self.box(65, y, 561, y + 60, "#43297a", "#8a55e8", tag=tag)
        self.text(313, y + 30, label, 20, anchor="center", tag=tag)
        self.c.tag_bind(tag, "<Button-1>", lambda _event: command())

    def tick(self):
        self.c.delete("clock")
        colour = "#ff6b8a" if self.left <= 5 else "#c9b0ff"
        self.text(561, 566, f"⏱ {self.left}s", 18, colour, True, "e", tag="clock")
        self.fit("clock")
        if self.left == 0:
            self.check(None)
        else:
            self.left -= 1
            self.timer = self.root.after(1000, self.tick)

    def background(self, base, glows):
        """Create a dark background with soft glows."""
        wide, high = self.size[0] // 4 + 1, self.size[1] // 4 + 1
        img = tk.PhotoImage(width=wide, height=high)
        rows = []
        for y in range(high):
            row = []
            for x in range(wide):
                px, py = (x * 4 - self.ox) / self.k, (y * 4 - self.oy) / self.k
                r, g, b = base
                for gx, gy, size, colour in glows:
                    t = 1 - ((px - gx) ** 2 + (py - gy) ** 2) / size ** 2
                    if t > 0:
                        r += colour[0] * t * t
                        g += colour[1] * t * t
                        b += colour[2] * t * t
                row.append("#%02x%02x%02x" % (min(int(r), 255), min(int(g), 255), min(int(b), 255)))
            rows.append("{" + " ".join(row) + "}")
        img.put(" ".join(rows))
        return img.zoom(4)

    def fit(self, what="all"):
        """Scale the drawing and centre it on the screen."""
        self.c.scale(what, 0, 0, self.k, self.k)
        self.c.move(what, self.ox, self.oy)
        for item in self.c.find_withtag("back"):
            self.c.coords(item, 0, 0)

    def box(self, x1, y1, x2, y2, fill, outline="", r=14, tag=""):
        points = [
            x1 + r, y1, x1 + r, y1, x2 - r, y1, x2 - r, y1, x2, y1,
            x2, y1 + r, x2, y1 + r, x2, y2 - r, x2, y2 - r, x2, y2,
            x2 - r, y2, x2 - r, y2, x1 + r, y2, x1 + r, y2,
            x1, y2, x1, y2 - r, x1, y2 - r, x1, y1 + r, x1, y1 + r, x1, y1,
        ]
        return self.c.create_polygon(points, smooth=True, fill=fill, outline=outline, tags=tag)

    def text(self, x, y, value, size, colour="#ffffff", bold=False, anchor="nw", width=0, tag=""):
        font = (FONT, -round(size * self.k), "bold" if bold else "normal")
        return self.c.create_text(
            x, y, text=value, font=font, fill=colour, anchor=anchor,
            width=width * self.k, tags=tag,
        )

    def robot(self):
        c, body, shade = self.c, "#d9c9ff", "#a98ee8"
        c.create_line(522, 85, 540, 65, fill=shade, width=5)
        c.create_oval(532, 55, 550, 73, fill="#f3eaff", outline=shade, width=4)
        self.box(430, 185, 498, 248, body, r=26)
        self.box(435, 238, 460, 275, shade, r=10)
        self.box(470, 238, 495, 275, shade, r=10)
        self.box(396, 65, 532, 188, body, r=55)
        self.box(413, 90, 515, 167, "#140a33", r=32)
        for x in (433, 473):
            c.create_arc(x, 110, x + 22, 132, start=0, extent=180, style="arc", outline="#fff", width=5)
        c.create_arc(448, 122, 482, 152, start=200, extent=140, style="arc", outline="#fff", width=4)
        c.create_line(440, 200, 405, 212, fill=shade, width=15, capstyle="round")
        c.create_polygon(362, 156, 410, 168, 404, 210, 372, 202, fill=shade)
        c.create_line(372, 204, 422, 216, fill=body, width=7)

    def page(self, heading):
        self.c.delete("all")
        self.c.create_image(0, 0, image=self.bg, anchor="nw", tags="back")
        self.text(51, 27, heading, 16, bold=True)
        self.text(49, 47, "MACHINE\nLEARNING", 30, bold=True)
        self.robot()

    def start(self, level=None):
        self.level = level or self.level
        self.questions = random.sample(LEVELS[self.level], ROUND)
        self.number = self.score = 0
        self.missed = []
        self.show_question()

    def show_question(self):
        self.page(f"{self.level.upper()}  {self.number + 1:02d}")
        question, self.answer, *wrong = self.questions[self.number]
        self.options = [self.answer, *wrong]
        random.shuffle(self.options)
        self.locked = False
        self.text(53, 332, question, 34, "#c9b0ff", True, "sw", 520)
        for i, option in enumerate(self.options):
            x, y = 65 + (i % 2) * 259, 348 + (i // 2) * 98
            tag = f"opt{i}"
            self.box(x, y, x + 237, y + 81, "#170d2c", "#4a2d7a", tag=(tag, f"card{i}"))
            self.box(x - 12, y + 13, x + 12, y + 68, "#321d58", r=10, tag=(tag, f"tab{i}"))
            self.text(x, y + 40, "ABCD"[i] + ".", 15, anchor="center", tag=tag)
            self.text(x + 33, y + 40, option, 19, anchor="w", width=195, tag=tag)
            self.c.tag_bind(tag, "<Button-1>", lambda _event, n=i: self.check(n))
            self.c.tag_bind(tag, "<Enter>", lambda _event, n=i: self.paint(n, "#43297a", "#8a55e8"))
            self.c.tag_bind(tag, "<Leave>", lambda _event, n=i: self.paint(n, "#170d2c", "#321d58"))
        self.text(53, 566, f"Press A, B, C or D      Score: {self.score}", 14, anchor="w")
        self.box(53, 590, 561, 598, "#2a1a4d", r=4)
        self.box(53, 590, 53 + 508 * (self.number + 1) // ROUND, 598, "#8a55e8", r=4)
        self.left = 15
        self.fit()
        self.tick()

    def paint(self, i, card, tab, force=False):
        if force or not self.locked:
            self.c.itemconfig(f"card{i}", fill=card)
            self.c.itemconfig(f"tab{i}", fill=tab)

    def key(self, event):
        key = event.char.lower()
        if key and key in "abcd" and not self.locked:
            self.check("abcd".index(key))

    def check(self, choice):
        if self.locked:
            return
        self.locked = True
        if self.timer is not None:
            self.root.after_cancel(self.timer)
            self.timer = None
        if choice is not None and self.options[choice] == self.answer:
            self.score += 1
        else:
            self.missed.append((self.questions[self.number][0], self.answer))
            if choice is not None:
                self.paint(choice, "#7f1d3a", "#c02650", True)
        self.paint(self.options.index(self.answer), "#14663a", "#1e9e58", True)
        self.root.after(1300, self.advance)

    def advance(self):
        self.number += 1
        if self.number < ROUND:
            self.show_question()
        else:
            self.result()

    def result(self):
        self.best[self.level] = max(self.best[self.level], self.score)
        self.page("RESULT")
        face = "🏆" if self.score >= 8 else "🙂" if self.score >= 5 else "📚"
        self.text(53, 340, f"{face} {self.score} / {ROUND}\nBest: {self.best[self.level]}", 46, "#c9b0ff", True, "sw")
        self.button(355, "Play again", self.start)
        self.button(510, "Choose level", self.home)
        if self.missed:
            self.button(432, "Review mistakes", self.review)
        self.fit()

    def review(self, i=0):
        question, answer = self.missed[i]
        self.page(f"MISTAKE {i + 1} OF {len(self.missed)}")
        self.text(53, 340, question, 32, "#c9b0ff", True, "sw", 520)
        self.text(53, 365, f"Answer: {answer}", 22, "#6ee7a0", True, width=510)
        if i + 1 < len(self.missed):
            self.button(480, "Next", lambda: self.review(i + 1))
        else:
            self.button(480, "Back to start", self.home)
        self.fit()


if __name__ == "__main__":
    window = tk.Tk()
    Quiz(window)
    window.mainloop()
