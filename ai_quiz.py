"""AI Quiz - a desktop app using only Python's standard library."""
import ctypes
import math
import os
import random
import struct
import subprocess
import sys
import tempfile
import time
import tkinter as tk
import wave

BG, CARD, HOVER = "#080a20", "#151540", "#2a2a6e"
WHITE, LILAC, CYAN = "#ffffff", "#cfc4ff", "#5ee7f2"
GREEN, RED = "#15803d", "#b91c1c"
ROUND = 10

# (question, correct answer, three wrong answers)
def bank(text):
    """50 topics, each asked two ways, gives 100 questions per level."""
    pairs = [line.split("|") for line in text.split("\n")]
    topics = []
    for term, meaning in pairs:
        others = [p for p in pairs if p[0] != term]
        one = (f"What does '{term}' mean?", meaning, *[p[1] for p in random.sample(others, 3)])
        two = (f"Which term means: {meaning[0].lower() + meaning[1:]}?", term, *[p[0] for p in random.sample(others, 3)])
        WHY[one[0]] = WHY[two[0]] = f"{term}: {meaning}."
        topics.append((one, two))
    return topics


WHY = {}
LEVELS = {
    "Easy": bank("""Artificial Intelligence|Machines doing tasks that need intelligence
Chatbot|A program that chats with people
Prompt|The instruction you give an AI
Data|Facts and examples a computer can use
Algorithm|Step-by-step rules to solve a problem
Robot|A machine that can carry out actions
Voice assistant|Software that obeys spoken requests
Face recognition|Identifying a person from their face
Speech recognition|Turning spoken words into text
Translation app|A tool that changes one language to another
Spam filter|A tool that catches junk email
Recommendation system|It suggests things you may like
Self-driving car|A vehicle that steers itself using sensors
Image generator|AI that makes pictures from text
Autocomplete|It guesses the rest of what you type
Machine learning|Computers learning patterns from data
Deepfake|Realistic fake media made with AI
Password|A secret used to unlock an account
Internet|A worldwide network of computers
Software|Programs that run on a computer
Hardware|The physical parts of a computer
Sensor|A part that measures the surroundings
Camera|A device that captures images
Microphone|A device that picks up sound
Cloud|Remote computers reached over the internet
App|A program made for a specific task
Search engine|A tool that finds web pages
Smartwatch|A small computer worn on the wrist
Navigation app|Software that plans your route
Text-to-speech|Reading written text aloud
Virtual reality|A fully computer-made 3D world
Augmented reality|Digital items added to the real view
Cybersecurity|Protecting systems from digital attacks
Phishing|A trick message that steals information
Privacy|Control over your personal information
Automation|Machines doing work with little human help
Programming|Writing instructions for computers
Python|A popular programming language for AI
Code|Written instructions a computer can follow
Bug|A mistake in a program
Database|An organised store of information
Server|A computer that provides services to others
Browser|Software used to view websites
Download|Copying a file to your device
Upload|Sending a file from your device
Backup|A spare copy of your files
Encryption|Scrambling data so others cannot read it
Firewall|A barrier that blocks unwanted network traffic
GPS|A satellite system that finds location
QR code|A square pattern a phone can scan"""),
    "Intermediate": bank("""Supervised learning|Learning from labelled examples
Unsupervised learning|Finding patterns without labels
Reinforcement learning|Learning through rewards and penalties
Training data|Examples used to teach a model
Test data|Unseen examples used for final checking
Validation data|Examples used to tune model settings
Model|The learned system that makes predictions
Feature|An input value used to predict
Label|The correct answer attached to an example
Classification|Predicting which category something is in
Regression|Predicting a continuous number
Clustering|Grouping similar items together
Neural network|Layers of connected units that learn
Deep learning|Learning with many-layered networks
NLP|AI that works with human language
Computer vision|AI that interprets images
Overfitting|Memorising training data too closely
Underfitting|A model too simple to learn the pattern
Bias in data|Unfair skew in the examples
Hallucination|A confident but made-up AI answer
Large language model|A model trained on vast amounts of text
Generative AI|AI that creates new content
Decision tree|A model that splits data by questions
Random forest|Many decision trees voting together
Linear regression|Fitting a straight line to data
Logistic regression|Estimating the chance of a class
Data cleaning|Fixing errors and gaps in data
Dataset|A collection of examples
Inference|Using a trained model on new input
Training|Adjusting a model using examples
Accuracy|The share of all predictions that are correct
Anomaly detection|Spotting unusual cases
Sentiment analysis|Judging whether text is positive or negative
Object detection|Locating items within a picture
OCR|Reading text from images
Data augmentation|Making altered copies of training examples
Outlier|A value far from the others
Normalisation|Rescaling values to a common range
API|A way for programs to talk to each other
GPU|A chip that does many calculations at once
Cross-validation|Testing on several different data splits
Transfer learning|Reusing knowledge from another task
Fine-tuning|Further training a ready-made model
Prompt engineering|Wording requests to get better answers
Recommender|A model that ranks items for a user
AI agent|A system that acts step by step toward a goal
Chain of thought|Reasoning written out in steps
Context window|The text a language model can consider at once
Multimodal AI|AI handling text, images or audio together
Human in the loop|A person checking or guiding the AI"""),
    "Advanced": bank("""Gradient descent|Stepping weights to reduce error
Backpropagation|Computing gradients layer by layer
Learning rate|The size of each update step
Epoch|One full pass over the training data
Batch size|Examples processed before one update
Loss function|A measure of how wrong predictions are
Activation function|It adds non-linearity to a network
ReLU|It outputs zero for negative inputs
Sigmoid|It squeezes values between 0 and 1
Softmax|It turns scores into probabilities
Dropout|Randomly switching off units in training
Regularisation|Penalising complexity to limit overfitting
Transformer|An architecture built on attention
Attention|Weighing which inputs matter most
Token|A piece of text a model processes
Embedding|A vector that represents meaning
CNN|A network using filters, common for images
RNN|A network that loops over sequences
LSTM|A recurrent network with memory gates
GAN|A generator competing with a discriminator
Autoencoder|A network that compresses then rebuilds input
Diffusion model|It generates by removing noise step by step
RAG|Retrieving documents to help answer
RLHF|Training with human preference feedback
Precision|Share of predicted positives that are right
Recall|Share of actual positives that are found
F1 score|Harmonic mean of precision and recall
Confusion matrix|A table of predicted against actual classes
ROC curve|True positive rate against false positive rate
K-means|Grouping points around K centres
KNN|Predicting from the closest examples
SVM|Separating classes with the widest margin
Naive Bayes|A classifier assuming independent features
PCA|Reducing dimensions by keeping most variance
Gradient boosting|Adding models that fix earlier errors
Bagging|Averaging models trained on resampled data
Hyperparameter|A setting chosen before training
Vanishing gradient|Updates shrinking in early layers
Batch normalisation|Rescaling layer inputs during training
Early stopping|Ending training when validation worsens
Quantisation|Storing weights with fewer bits
Distillation|A small model learning from a large one
Pruning|Removing less important weights
Temperature|A setting that controls output randomness
Zero-shot|Doing a task with no examples given
Few-shot|Doing a task from a handful of examples
Q-learning|Learning the value of actions in states
Markov decision process|A framework of states, actions and rewards
Cosine similarity|Comparing vectors by their angle
Tokeniser|The tool that splits text into tokens"""),
}

W, H = 611, 608
FONT = "Bahnschrift"


try:
    import winsound                      # built into Python on Windows
except ImportError:
    winsound = None

# name: list of (pitch in Hz, length in milliseconds)
SOUNDS = {"start": [(523, 90), (659, 90), (784, 90), (1047, 260)],
          "right": [(988, 90), (1319, 380)],
          "wrong": [(330, 160), (247, 340)],
          "caught": [(392, 160), (311, 160), (233, 450)],
          "warn": [(1200, 70)],
          "end": [(523, 110), (659, 110), (784, 110), (1047, 160), (784, 110), (1047, 450)]}


def make_sounds():
    """Create soft chime .wav files, which sound much nicer than plain beeps."""
    rate, paths = 22050, {}
    folder = tempfile.mkdtemp()
    for name, notes in SOUNDS.items():
        data = bytearray()
        for pitch, length in notes:
            count = rate * length // 1000
            for i in range(count):
                t = 2 * math.pi * pitch * i / rate
                tone = math.sin(t) + 0.35 * math.sin(2 * t) + 0.15 * math.sin(3 * t)
                fade = min(1, i / 150) * (1 - i / count) ** 1.5     # soft start and end
                data += struct.pack("<h", int(12000 * tone * fade))
        paths[name] = os.path.join(folder, name + ".wav")
        with wave.open(paths[name], "wb") as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(rate)
            f.writeframes(bytes(data))
    return paths


def make_music():
    """Create an upbeat 4-bar loop: kick, hi-hat, bass and melody."""
    rate, beat = 22050, 60 / 128                       # 128 beats per minute
    mix = [0.0] * int(rate * beat * 16)
    noise = random.Random(1)

    def add(start, length, wave_at, volume):
        first = int(rate * start * beat)
        count = int(rate * length * beat)
        for i in range(min(count, len(mix) - first)):
            fade = min(1, i / 60) * (1 - i / count) ** 2
            mix[first + i] += volume * fade * wave_at(i / rate)

    def note(midi):
        step = 2 * math.pi * 440 * 2 ** ((midi - 69) / 12)
        return lambda t: math.sin(step * t) + 0.3 * math.sin(2 * step * t)

    for bar, root in enumerate((45, 41, 48, 43)):      # A, F, C, G
        third = 3 if root == 45 else 4
        for b in range(4):
            at = bar * 4 + b
            add(at, 0.6, lambda t: math.sin(2 * math.pi * (50 * t + 4 * (1 - math.exp(-30 * t)))), 0.9)
            add(at + 0.5, 0.2, lambda t: noise.uniform(-1, 1), 0.18)          # hi-hat
            add(at + 0.5, 0.45, note(root), 0.45)                             # bass
            if b % 2:
                add(at, 0.35, lambda t: noise.uniform(-1, 1), 0.3)            # clap
        for i, up in enumerate((0, third, 7, 12, 7, third, 12, 7) * 2):       # melody
            add(bar * 4 + i / 4, 0.25, note(root + 24 + up), 0.16)

    path = os.path.join(tempfile.mkdtemp(), "music.wav")
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes(b"".join(struct.pack("<h", int(6000 * max(-2, min(2, v)))) for v in mix))
    return path


def mci(command):
    """Windows media player, so music keeps going while sound effects play."""
    ctypes.windll.winmm.mciSendStringW(command, None, 0, None)


def speak(text):
    """Read text aloud in a soft voice. Returns the process, or None."""
    env = dict(os.environ, QUIZ_LINE=text)
    if sys.platform == "win32":
        command = ["powershell", "-NoProfile", "-Command",
                   "Add-Type -AssemblyName System.Speech; "
                   "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                   "$s.SelectVoiceByHints('Female'); $s.Rate = -2; $s.Volume = 75; "
                   "$s.Speak($env:QUIZ_LINE)"]
    elif sys.platform == "darwin":
        command = ["say", "-v", "Samantha", "-r", "150", text]
    else:
        command = ["espeak", "-v", "en+f3", "-s", "135", "-a", "75", text]
    try:
        return subprocess.Popen(command, env=env,
                                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except OSError:
        return None                                     # no voice on this computer


class Quiz:
    def __init__(self, root):
        self.root = root
        root.title("AI Quiz")
        root.attributes("-fullscreen", True)
        root.bind("<Escape>", lambda e: root.destroy())
        sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
        self.k = min(sw / W, sh / H)                                  # zoom factor
        self.ox, self.oy = (sw - W * self.k) / 2, (sh - H * self.k) / 2  # centring
        self.size = sw, sh
        self.c = tk.Canvas(root, width=sw, height=sh, highlightthickness=0)
        self.c.pack(fill="both", expand=True)
        self.bg = self.background((10, 3, 22), [(20, 0, 300, (95, 20, 170)), (0, 330, 190, (75, 0, 140)),
                                               (590, 170, 220, (40, 10, 90))])
        root.bind("<Key>", self.key)
        self.waiting = False
        self.muted, self.second = False, 0
        self.voice = None
        root.bind("<m>", self.toggle_sound)
        root.bind("<M>", self.toggle_sound)
        self.best = dict.fromkeys(LEVELS, 0)
        self.sounds = make_sounds() if winsound else {}
        if winsound:
            mci(f'open "{make_music()}" type mpegvideo alias music')
            mci("setaudio music volume to 400")          # quieter than the effects
            mci("play music repeat")
        self.level, self.timer, self.locked = 'Easy', None, True
        self.navy = self.background((5, 18, 40), [(420, 150, 330, (10, 55, 95)), (80, 120, 220, (8, 30, 70))])
        self.home()
        self.blink()

    def blink(self, closed=False):
        """Close the front-page robot's eyes briefly every few seconds."""
        self.c.itemconfig("eye", state="hidden" if closed else "normal")
        self.c.itemconfig("lid", state="normal" if closed else "hidden")
        delay = 160 if closed else random.randint(2000, 4000)
        if closed and hasattr(self, "look"):         # look somewhere new while blinking
            new = random.choice((-9, 0, 9))
            for tag in ("eye", "lid"):
                self.c.move(tag, (new - self.look) * self.k if self.on_home else 0, 0)
            self.look = new
        self.root.after(delay, self.blink, not closed)

    def home(self):
        c, cyan = self.c, "#4ee6f0"
        self.on_home = True
        c.delete("all")
        c.create_image(0, 0, image=self.navy, anchor="nw", tags="back")
        c.create_line(611, 40, 530, 40, 490, 75, fill="#1c7f92", width=3)
        c.create_oval(480, 66, 500, 86, outline=cyan, width=3)
        c.create_line(0, 375, 25, 375, 48, 340, fill="#1c7f92", width=3)
        self.head()
        for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):        # title glow
            self.text(45 + dx, 45 + dy, "AI Quiz", 82, "#3b6ea8")
        self.text(45, 45, "AI Quiz", 82)
        self.text(48, 160, "Choose your level", 20, "#b9d6ee")
        notes = ("AI basics and everyday uses.", "How machines learn from data.", "Models, algorithms and metrics.")
        for i, (name, note) in enumerate(zip(LEVELS, notes)):
            y, tag = 208 + i * 105, f"level{i}"
            self.box(45, y, 343, y + 90, "#04101f", "#cfe8ff", r=22, tag=(tag, f"edge{i}"))
            self.text(75, y + 14, name, 21, cyan, True, tag=tag)
            self.text(75, y + 48, note, 14, tag=tag)
            c.tag_bind(tag, "<Button-1>", lambda e, n=name: self.start(n))
            c.tag_bind(tag, "<Enter>", lambda e, n=i: c.itemconfig(f"edge{n}", fill="#123a5c"))
            c.tag_bind(tag, "<Leave>", lambda e, n=i: c.itemconfig(f"edge{n}", fill="#04101f"))
        c.create_rectangle(0, 525, W, H, fill="#04101f", outline="#cfe8ff")
        self.text(45, 545, "100 questions per level\n10 per round  |  M: music/sound", 15)
        self.text(566, 545, "\n".join(f"{n}: best {v}/10" for n, v in self.best.items()), 13, cyan, anchor="ne")
        self.fit()

    def head(self):
        """Show robot.png if it is beside this file, else draw a robot."""
        c = self.c
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
        if os.path.exists(path):
            img = tk.PhotoImage(file=path)
            # shrink by a whole number until it fits 265 x 485 pixels
            step = max(1, -(-img.width() // int(265 * self.k)), -(-img.height() // int(485 * self.k)))
            self.photo = img.subsample(step)
            c.create_image(W, 525, image=self.photo, anchor="se")
            return
        cyan, cx = "#4ee6f0", 480
        def oval(x, y, rx, ry, fill, outline="", width=1):
            c.create_oval(x-rx, y-ry, x+rx, y+ry, fill=fill, outline=outline, width=width)
        for r, colour in ((130, "#08203c"), (108, "#0a2a4a")):         # halo
            oval(cx, 245, r, r, "", colour, 10)
        self.box(385, 370, 575, 530, "#9fb0c6", r=60)                  # body shade
        self.box(392, 370, 560, 530, "#dce6f2", r=55)                  # body
        oval(cx, 435, 30, 30, "#07264a", cyan, 3)
        oval(cx, 435, 13, 13, cyan)
        for y in (335, 350, 365):                                      # neck
            self.box(450, y, 510, y+12, "#66788f", r=5)
        c.create_line(cx, 165, cx, 120, fill="#9fb0c6", width=6)       # antenna
        oval(cx, 115, 11, 11, cyan, "#bff8ff", 3)
        for x in (375, 585):                                           # ears
            oval(x, 250, 22, 38, "#8296ae")
            oval(x, 250, 10, 22, cyan)
        self.box(378, 158, 582, 340, "#aebdd0", r=75)                  # head shade
        self.box(380, 158, 570, 332, "#eef4fb", r=70)                  # head
        self.box(400, 195, 555, 305, "#061a33", cyan, r=45)            # face
        self.look = 0
        for x in (440, 515):
            c.create_oval(x-17, 220, x+17, 260, fill="#0e5f7a", outline="", tags="eye")
            c.create_oval(x-11, 226, x+11, 254, fill=cyan, outline="", tags="eye")
            c.create_oval(x-8, 230, x, 238, fill="#ffffff", outline="", tags="eye")
            c.create_line(x-15, 240, x+15, 240, fill=cyan, width=6, capstyle="round",
                          state="hidden", tags="lid")
        c.create_arc(453, 245, 503, 288, start=210, extent=120, style="arc", outline=cyan, width=4)
        c.create_arc(398, 170, 500, 250, start=95, extent=60, style="arc", outline="#ffffff", width=6)

    def button(self, y, label, command):
        tag = f"button{y}"
        self.box(65, y, 561, y+60, "#43297a", "#8a55e8", tag=tag)
        self.text(313, y+30, label, 20, anchor="center", tag=tag)
        self.c.tag_bind(tag, "<Button-1>", lambda e: command())

    def tick(self):
        """Redraw the clock and move the robot closer."""
        c = self.c
        c.delete("clock")
        left = max(0, self.deadline - time.monotonic())
        colour = "#ff6b8a" if left <= 5 else "#c9b0ff"
        self.text(561, 540, f"ROBOT IS COMING!  {int(left + 0.99)}s", 15, colour, True, "e", tag="clock")
        c.create_line(0, 224, 611, 224, fill="#4a2d7a", width=3, tags="clock")   # floor
        self.text(548, 192, "\U0001F9D1", 40, anchor="center", tag="clock")        # you
        x = 10 + 370 * (1 - left / self.limit)                  # robot walks left to right
        self.big_robot(x, "#ff6b8a" if left <= 5 else "#5ee7f2", int(left * 4) % 2)
        self.fit("clock")
        second = int(left + 0.99)
        if 0 < second <= 5 and second != self.second:
            self.play("warn")
        self.second = second
        if left == 0:
            self.check(None)
        else:
            self.timer = self.root.after(100, self.tick)

    def big_robot(self, x, light, step):
        c = self.c
        def part(x1, y1, x2, y2, fill, r=14):
            self.box(x + x1, y1, x + x2, y2, fill, r=r, tag="clock")
        part(38, 175, 65, 222 - step * 10, "#8f9db8")           # legs
        part(85, 175, 112, 212 + step * 10, "#8f9db8")
        part(28, 108, 122, 184, "#dce6f2", 30)                  # body
        part(5, 112 + step * 8, 27, 172 + step * 8, "#aebdd0")  # arms
        part(123, 120 - step * 8, 145, 180 - step * 8, "#aebdd0")
        c.create_line(x + 75, 30, x + 75, 10, fill="#aebdd0", width=5, tags="clock")
        c.create_oval(x + 67, 3, x + 83, 19, fill=light, outline="", tags="clock")
        part(22, 28, 128, 106, "#eef4fb", 36)                   # head
        part(40, 45, 125, 90, "#061a33", 20)                    # visor
        for ex in (x + 70, x + 103):
            c.create_oval(ex - 8, 58, ex + 8, 74, fill=light, outline="", tags=("clock", "eye"))
            c.create_line(ex - 10, 66, ex + 10, 66, fill=light, width=5, state="hidden",
                          tags=("clock", "lid"))
        c.create_oval(x + 60, 130, x + 90, 160, fill=light, outline="#07264a", width=4, tags="clock")

    def background(self, base, glows):
        """A dark image with soft glows."""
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
        """Scale the drawing up and centre it on the screen."""
        self.c.scale(what, 0, 0, self.k, self.k)
        self.c.move(what, self.ox, self.oy)
        for item in self.c.find_withtag("back"):
            self.c.coords(item, 0, 0)

    def box(self, x1, y1, x2, y2, fill, outline="", r=14, tag=""):
        points = [x1+r, y1, x1+r, y1, x2-r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y1+r,
                  x2, y2-r, x2, y2-r, x2, y2, x2-r, y2, x2-r, y2, x1+r, y2, x1+r, y2,
                  x1, y2, x1, y2-r, x1, y2-r, x1, y1+r, x1, y1+r, x1, y1]
        return self.c.create_polygon(points, smooth=True, fill=fill, outline=outline, tags=tag)

    def text(self, x, y, value, size, colour="#ffffff", bold=False, anchor="nw", width=0, tag=""):
        font = (FONT, -round(size * self.k), "bold" if bold else "normal")
        return self.c.create_text(x, y, text=value, font=font, fill=colour,
                                  anchor=anchor, width=width * self.k, tags=tag)

    def robot(self):
        c, body, shade = self.c, "#d9c9ff", "#a98ee8"
        c.create_line(522, 85, 540, 65, fill=shade, width=5)
        c.create_oval(532, 55, 550, 73, fill="#f3eaff", outline=shade, width=4)
        self.box(430, 185, 498, 248, body, r=26)                        # body
        self.box(435, 238, 460, 275, shade, r=10)                       # legs
        self.box(470, 238, 495, 275, shade, r=10)
        self.box(396, 65, 532, 188, body, r=55)                         # head
        self.box(413, 90, 515, 167, "#140a33", r=32)                    # face
        for x in (433, 473):
            c.create_arc(x, 110, x+22, 132, start=0, extent=180, style="arc", outline="#fff", width=5)
        c.create_arc(448, 122, 482, 152, start=200, extent=140, style="arc", outline="#fff", width=4)
        c.create_line(440, 200, 405, 212, fill=shade, width=15, capstyle="round")
        c.create_polygon(362, 156, 410, 168, 404, 210, 372, 202, fill=shade)   # laptop
        c.create_line(372, 204, 422, 216, fill=body, width=7)

    def page(self, heading):
        self.c.delete("all")
        self.c.create_image(0, 0, image=self.bg, anchor="nw", tags="back")
        self.text(51, 27, heading, 16, bold=True)
        self.text(49, 47, "MACHINE\nLEARNING", 30, bold=True)
        self.robot()

    def play(self, name):
        if self.muted:
            return
        if winsound is None:
            self.root.bell()
            return

        winsound.PlaySound(self.sounds[name], winsound.SND_FILENAME | winsound.SND_ASYNC)

    def toggle_sound(self, event=None):
        self.muted = not self.muted
        if winsound:
            mci("pause music" if self.muted else "resume music")
        if self.muted:
            self.hush()

    def hush(self):
        """Stop the voice and bring the music back up."""
        if self.voice and self.voice.poll() is None:
            self.voice.kill()
        self.voice = None
        if winsound:
            mci("setaudio music volume to 400")

    def finish_explanation(self):
        """Move on only after the voice has finished."""
        if self.voice and self.voice.poll() is None:
            self.root.after(200, self.finish_explanation)
        else:
            self.hush()
            self.root.after(2500, self.advance)

    def start(self, level=None):
        self.play("start")
        self.on_home = False
        self.level = level or self.level
        self.questions = [random.choice(t) for t in random.sample(LEVELS[self.level], ROUND)]
        self.number = self.score = 0
        self.missed = []
        self.show_question()

    def show_question(self):
        self.c.delete("all")
        self.c.create_image(0, 0, image=self.bg, anchor="nw", tags="back")
        question, self.answer, *wrong = self.questions[self.number]
        self.options = [self.answer, *wrong]
        random.shuffle(self.options)
        self.locked = False
        self.text(53, 332, question, 34, "#c9b0ff", True, "sw", 520)
        for i, option in enumerate(self.options):
            x, y = 65 + (i % 2) * 259, 348 + (i // 2) * 98
            tag = f"opt{i}"
            self.box(x, y, x+237, y+81, "#170d2c", "#4a2d7a", tag=(tag, f"card{i}"))
            self.box(x-12, y+13, x+12, y+68, "#321d58", r=10, tag=(tag, f"tab{i}"))
            self.text(x, y+40, "ABCD"[i] + ".", 15, anchor="center", tag=tag)
            self.text(x+33, y+40, option, 17, anchor="w", width=195, tag=tag)
            self.c.tag_bind(tag, "<Button-1>", lambda e, n=i: self.check(n))
            self.c.tag_bind(tag, "<Enter>", lambda e, n=i: self.paint(n, "#43297a", "#8a55e8"))
            self.c.tag_bind(tag, "<Leave>", lambda e, n=i: self.paint(n, "#170d2c", "#321d58"))
        self.text(53, 540, f"{self.level}  {self.number + 1}/{ROUND}   Score {self.score}", 14, anchor="w")
        self.box(53, 590, 561, 598, "#2a1a4d", r=4)
        self.box(53, 590, 53 + 508 * (self.number + 1) // ROUND, 598, "#8a55e8", r=4)
        self.limit = 15 - self.number              # 15s, 14s, 13s ... 6s
        self.deadline = time.monotonic() + self.limit
        self.fit()
        self.tick()

    def paint(self, i, card, tab, force=False):
        if force or not self.locked:
            self.c.itemconfig(f"card{i}", fill=card)
            self.c.itemconfig(f"tab{i}", fill=tab)

    def key(self, event):
        k = event.char.lower()
        if k and k in "abcd" and not self.locked:
            self.check("abcd".index(k))

    def check(self, choice):
        if self.locked:
            return
        self.locked = True
        self.root.after_cancel(self.timer)
        right = choice is not None and self.options[choice] == self.answer
        self.play("right" if right else "caught" if choice is None else "wrong")
        if choice is not None and self.options[choice] == self.answer:
            self.score += 1
        else:
            self.missed.append((self.questions[self.number][0], self.answer))
            if choice is not None:
                self.paint(choice, "#7f1d3a", "#c02650", True)
        self.paint(self.options.index(self.answer), "#14663a", "#1e9e58", True)
        self.root.after(900, self.explain, choice)

    def explain(self, choice):
        for i in range(4):
            self.c.delete(f"opt{i}")
        right = choice is not None and self.options[choice] == self.answer
        head = "\u2705 Correct!" if right else "\U0001F916 The robot caught you!" if choice is None else "\u274C Not quite"
        self.box(53, 345, 561, 525, "#170d2c", "#8a55e8", tag="why")
        self.text(75, 358, head, 22, "#6ee7a0" if right else "#ff6b8a", True, tag="why")
        self.text(75, 395, f"Answer: {self.answer}", 16, bold=True, width=465, tag="why")
        line = WHY[self.questions[self.number][0]]
        size = 15                                   # shrink until it fits on one line
        item = self.text(75, 440, line, size, "#6ee7f2", tag="why")
        while size > 9 and self.c.bbox(item)[2] - self.c.bbox(item)[0] > 465 * self.k:
            size -= 1
            self.c.itemconfig(item, font=(FONT, -round(size * self.k)))
        self.c.itemconfig(item, text="")
        self.fit("why")
        self.waiting = True
        if not self.muted:
            if winsound:
                mci("setaudio music volume to 120")      # quieter while speaking
            self.voice = speak(line)
        self.type_line(item, line)

    def type_line(self, item, line, n=0):
        """Show the explanation letter by letter, as if it is being typed."""
        if not self.waiting:
            return
        done = n >= len(line)
        self.c.itemconfig(item, text=line[:n] + ("" if done else "\u258c"))
        if done:
            self.finish_explanation()
        else:
            self.root.after(40, self.type_line, item, line, n + 1)

    def advance(self):
        if not self.waiting:
            return
        self.waiting = False
        self.number += 1
        if self.number < ROUND:
            self.show_question()
        else:
            self.result()

    def result(self):
        self.play("end")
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
    game = Quiz(window)
    window.mainloop()
    game.hush()
