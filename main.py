import tkinter as tk
from tkinter import font
import random
import math

# ─── Color Palette ────────────────────────────────────────────────────────────
BG          = "#0a0a14"
CARD_BG     = "#12122a"
CARD_BORDER = "#1e1e4a"
ACCENT      = "#7c3aed"
ACCENT2     = "#a855f7"
NEON        = "#06d6a0"
NEON2       = "#00b4d8"
WARN        = "#ffd166"
DANGER      = "#ef476f"
TEXT_WHITE  = "#f0f0ff"
TEXT_DIM    = "#6b6b9a"
TEXT_DARK   = "#2a2a4a"
BTN_NORMAL  = "#1e1e4a"
BTN_HOVER   = "#2d2d6a"
BTN_CORRECT = "#064e3b"
BTN_WRONG   = "#7f1d1d"
BTN_BORDER  = "#3b3b7a"

# ─── Topic Colors ─────────────────────────────────────────────────────────────
TOPIC_COLORS = {
    "Variables": NEON,
    "Conditionals": "#f72585",
    "Functions": "#4cc9f0",
    "Loops": "#f8961e",
    "Exception Handling": "#7209b7",
    "Libraries": "#43aa8b",
    "File I/O": "#f94144",
    "Regular Expression": "#f9c74f",
    "OOP": "#577590"
}

# ─── Questions Bank by Topic ───────────────────────────────────────────────────
QUESTIONS_BY_TOPIC = {
    "Variables": [
        {
            "question": "Which of the following is a valid variable name in Python?",
            "options": ["2var", "_var", "my-var", "var name"],
            "answer": 1,
            "difficulty": "Easy"
        },
        {
            "question": "What is the output of: x = 5; y = x; x = 10; print(y)?",
            "options": ["5", "10", "None", "Error"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "Which data type is mutable?",
            "options": ["int", "str", "list", "tuple"],
            "answer": 2,
            "difficulty": "Easy"
        },
        {
            "question": "What is the output of: a = b = c = 10?",
            "options": ["Syntax Error", "Assigns 10 to all", "Only a gets 10", "Creates a tuple"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "What is variable scope?",
            "options": ["The size of variable", "Where variable can be accessed", "The variable's value", "The variable's type"],
            "answer": 1,
            "difficulty": "Medium"
        }
    ],
    
    "Conditionals": [
        {
            "question": "What is the output of: 5 if True else 10?",
            "options": ["5", "10", "True", "Syntax Error"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "Which operator is used for 'not equal to'?",
            "options": ["!=", "<>", "=!", "not="],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "What does 'elif' stand for?",
            "options": ["else if", "elseif", "elif", "All of the above"],
            "answer": 2,
            "difficulty": "Easy"
        },
        {
            "question": "What is the output of: x = 5; print('Even' if x % 2 == 0 else 'Odd')?",
            "options": ["Even", "Odd", "None", "Error"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "Which statement is used for multiple conditions?",
            "options": ["if-elif-else", "switch-case", "when-otherwise", "cond"],
            "answer": 0,
            "difficulty": "Easy"
        }
    ],
    
    "Functions": [
        {
            "question": "Which keyword is used to define a function?",
            "options": ["func", "define", "def", "function"],
            "answer": 2,
            "difficulty": "Easy"
        },
        {
            "question": "What is a lambda function?",
            "options": ["A named function", "An anonymous one-line function", "A built-in function", "A recursive function"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "What does *args allow in a function?",
            "options": ["Keyword arguments", "Variable positional args", "Default values", "Named tuples"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "What is the output of: def func(x=[]): x.append(1); return x; print(func()); print(func())?",
            "options": ["[1] [1]", "[1] [1,1]", "Error", "None None"],
            "answer": 1,
            "difficulty": "Hard"
        },
        {
            "question": "What does **kwargs represent?",
            "options": ["Keyword arguments", "Power kwargs", "Kilo watts", "Key workers"],
            "answer": 0,
            "difficulty": "Medium"
        }
    ],
    
    "Loops": [
        {
            "question": "What does range(1, 5) produce?",
            "options": ["1,2,3,4,5", "1,2,3,4", "0,1,2,3,4", "1,2,3"],
            "answer": 1,
            "difficulty": "Easy"
        },
        {
            "question": "Which loop runs at least once?",
            "options": ["for", "while", "do-while", "None in Python"],
            "answer": 3,
            "difficulty": "Medium"
        },
        {
            "question": "What is the output of: for i in range(3): print(i, end=' ')?",
            "options": ["0 1 2", "1 2 3", "0 1 2 3", "1 2"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "What does 'break' do in a loop?",
            "options": ["Skips iteration", "Exits the loop", "Continues to next iteration", "Breaks the program"],
            "answer": 1,
            "difficulty": "Easy"
        },
        {
            "question": "What is the output of: for i in range(2, 10, 2): print(i, end=' ')?",
            "options": ["2 4 6 8", "2 4 6 8 10", "2 4 6", "4 6 8"],
            "answer": 0,
            "difficulty": "Medium"
        }
    ],
    
    "Exception Handling": [
        {
            "question": "Which keyword is used for exception handling?",
            "options": ["catch", "rescue", "except", "handle"],
            "answer": 2,
            "difficulty": "Easy"
        },
        {
            "question": "What does 'finally' clause do?",
            "options": ["Always executes", "Executes only on error", "Executes only on success", "Never executes"],
            "answer": 0,
            "difficulty": "Medium"
        },
        {
            "question": "Which exception is raised for division by zero?",
            "options": ["ValueError", "TypeError", "ZeroDivisionError", "ArithmeticError"],
            "answer": 2,
            "difficulty": "Easy"
        },
        {
            "question": "What is the output of: try: 1/0 except: print('Error')?",
            "options": ["Error", "ZeroDivisionError", "Nothing", "Exception"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "Which statement is used to raise an exception?",
            "options": ["throw", "raise", "except", "error"],
            "answer": 1,
            "difficulty": "Easy"
        }
    ],
    
    "Libraries": [
        {
            "question": "Which module is used for random number generation?",
            "options": ["math", "random", "rand", "numbers"],
            "answer": 1,
            "difficulty": "Easy"
        },
        {
            "question": "What does 'import math' do?",
            "options": ["Imports math functions", "Does math operations", "Creates math variable", "All of the above"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "Which module provides abstract base classes?",
            "options": ["abc", "base", "abstract", "meta"],
            "answer": 0,
            "difficulty": "Hard"
        },
        {
            "question": "What does functools.lru_cache do?",
            "options": ["Logs function calls", "Limits recursion", "Caches function results", "Runs functions lazily"],
            "answer": 2,
            "difficulty": "Hard"
        },
        {
            "question": "Which module is used for datetime operations?",
            "options": ["time", "date", "datetime", "calendar"],
            "answer": 2,
            "difficulty": "Medium"
        }
    ],
    
    "File I/O": [
        {
            "question": "Which function is used to open a file?",
            "options": ["open()", "file()", "read()", "load()"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "What mode is used to read a file?",
            "options": ["'r'", "'w'", "'a'", "'x'"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "Which method reads all lines into a list?",
            "options": ["read()", "readline()", "readlines()", "readall()"],
            "answer": 2,
            "difficulty": "Medium"
        },
        {
            "question": "What does 'with' statement do for file handling?",
            "options": ["Opens file", "Closes file automatically", "Reads file", "Writes file"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "Which mode appends to a file?",
            "options": ["'r+'", "'w'", "'a'", "'x'"],
            "answer": 2,
            "difficulty": "Easy"
        }
    ],
    
    "Regular Expression": [
        {
            "question": "Which module handles regular expressions in Python?",
            "options": ["regex", "re", "regular", "pattern"],
            "answer": 1,
            "difficulty": "Easy"
        },
        {
            "question": "What does '.' match in regex?",
            "options": ["Dot character", "Any character except newline", "Decimal point", "End of string"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "Which function searches for a pattern at the beginning?",
            "options": ["search()", "match()", "find()", "startswith()"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "What does '*' mean in regex?",
            "options": ["Zero or more", "One or more", "Zero or one", "Exactly one"],
            "answer": 0,
            "difficulty": "Easy"
        },
        {
            "question": "Which function replaces patterns in a string?",
            "options": ["replace()", "sub()", "substitute()", "change()"],
            "answer": 1,
            "difficulty": "Medium"
        }
    ],
    
    "OOP": [
        {
            "question": "What does __init__ do in a Python class?",
            "options": ["Destroys the object", "Initializes instance variables", "Defines a module", "Creates a copy"],
            "answer": 1,
            "difficulty": "Medium"
        },
        {
            "question": "What does @staticmethod do?",
            "options": ["Creates a class method", "Creates a method without self/cls", "Makes method private", "Overrides parent method"],
            "answer": 1,
            "difficulty": "Hard"
        },
        {
            "question": "What does __slots__ do in a class?",
            "options": ["Limits number of methods", "Restricts attributes to save memory", "Enables inheritance", "Defines property getters"],
            "answer": 1,
            "difficulty": "Hard"
        },
        {
            "question": "What is inheritance in OOP?",
            "options": ["Hiding data", "Acquiring properties from parent class", "Creating multiple objects", "Deleting objects"],
            "answer": 1,
            "difficulty": "Easy"
        },
        {
            "question": "What is polymorphism?",
            "options": ["Many forms", "Single form", "No form", "All forms"],
            "answer": 0,
            "difficulty": "Medium"
        }
    ]
}

TOTAL_QUESTIONS = 10
TIME_PER_QUESTION = 20  # seconds

DIFF_COLORS = {"Easy": NEON, "Medium": WARN, "Hard": DANGER}


class PythonQuiz(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🐍  Python Quiz Challenge")
        self.configure(bg=BG)
        
        # Make window resizable
        self.resizable(True, True)
        
        # Get screen dimensions
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        # Set initial window size (70% of screen, with limits)
        self.window_width = min(int(screen_width * 0.7), 1200)
        self.window_height = min(int(screen_height * 0.8), 900)
        
        # Set minimum window size
        self.minsize(800, 700)
        
        # Set maximum window size (optional)
        self.maxsize(1600, 1200)
        
        self._build_fonts()

        self.questions = []
        self.q_index = 0
        self.score = 0
        self.time_left = TIME_PER_QUESTION
        self._timer_id = None
        self._lock = False
        self.selected_topic = None
        self._particles = []
        self._current_screen = None
        
        # Bind resize event
        self.bind("<Configure>", self._on_resize)

        self._show_splash()
        self._center_window()

    # ── Fonts ──────────────────────────────────────────────────────────────────
    def _build_fonts(self):
        # Base font sizes (will be scaled)
        self.base_font_size = max(10, min(16, int(self.window_width / 60)))
        
        self.f_title = font.Font(family="Courier New", size=self.base_font_size + 8, weight="bold")
        self.f_heading = font.Font(family="Courier New", size=self.base_font_size + 2, weight="bold")
        self.f_body = font.Font(family="Courier New", size=self.base_font_size)
        self.f_small = font.Font(family="Courier New", size=self.base_font_size - 2)
        self.f_big = font.Font(family="Courier New", size=self.base_font_size + 20, weight="bold")
        self.f_btn = font.Font(family="Courier New", size=self.base_font_size, weight="bold")
        self.f_diff = font.Font(family="Courier New", size=self.base_font_size - 3, weight="bold")
    
    def _scale_fonts(self):
        # Rebuild fonts with new base size
        self.base_font_size = max(10, min(16, int(self.winfo_width() / 60)))
        self.f_title.configure(size=self.base_font_size + 8)
        self.f_heading.configure(size=self.base_font_size + 2)
        self.f_body.configure(size=self.base_font_size)
        self.f_small.configure(size=self.base_font_size - 2)
        self.f_big.configure(size=self.base_font_size + 20)
        self.f_btn.configure(size=self.base_font_size)
        self.f_diff.configure(size=self.base_font_size - 3)

    # ── Topic Selection Screen ─────────────────────────────────────────────────
    def _show_topic_selection(self):
        self._clear()
        self._current_screen = "topic_selection"
        
        # Main container with scrollbar
        main_canvas, main_frame = self._create_scrollable_frame()
        
        # ── Content with responsive layout ──────────────────
        content_frame = tk.Frame(main_frame, bg=BG)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure grid weights
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_rowconfigure(0, weight=0)  # Title
        content_frame.grid_rowconfigure(1, weight=0)  # Decorative line
        content_frame.grid_rowconfigure(2, weight=0)  # Subtitle
        content_frame.grid_rowconfigure(3, weight=1)  # Topics grid
        content_frame.grid_rowconfigure(4, weight=0)  # Stats
        content_frame.grid_rowconfigure(5, weight=0)  # Button
        
        # ── Title ─────────────────────────────────────────
        title_frame = tk.Frame(content_frame, bg=BG)
        title_frame.grid(row=0, column=0, pady=(10, 5))
        
        tk.Label(title_frame, text="🐍", font=font.Font(size=self.base_font_size * 3), 
                bg=BG, fg=TEXT_WHITE).pack()
        tk.Label(title_frame, text="SELECT TOPIC", font=self.f_title, 
                bg=BG, fg=ACCENT2).pack()
        
        # ── Decorative Line ──────────────────────────────────
        line_frame = tk.Frame(content_frame, bg=BG, height=2)
        line_frame.grid(row=1, column=0, pady=5)
        
        line_canvas = tk.Canvas(line_frame, bg=BG, bd=0, highlightthickness=0, 
                               height=2, width=int(self.window_width * 0.4))
        line_canvas.pack()
        line_canvas.create_rectangle(0, 0, int(self.window_width * 0.4), 2, fill=ACCENT, outline="")
        
        # ── Subtitle ─────────────────────────────────────────
        subtitle_frame = tk.Frame(content_frame, bg=BG)
        subtitle_frame.grid(row=2, column=0, pady=5)
        
        tk.Label(subtitle_frame, text="Choose a Python topic to test your knowledge",
                font=self.f_body, bg=BG, fg=TEXT_DIM, wraplength=600).pack()
        
        # ── Topics Grid ──────────────────────────────────────
        topics_frame = tk.Frame(content_frame, bg=BG)
        topics_frame.grid(row=3, column=0, pady=10, sticky="nsew")
        
        # Configure grid columns to be equal width
        for i in range(3):
            topics_frame.grid_columnconfigure(i, weight=1, uniform="topic")
        
        # Calculate number of rows needed
        topics = list(QUESTIONS_BY_TOPIC.keys())
        num_rows = (len(topics) + 2) // 3
        
        # Configure grid rows to distribute space evenly
        for i in range(num_rows):
            topics_frame.grid_rowconfigure(i, weight=1, uniform="topic_row")
        
        self.topic_buttons = []
        
        for i, topic in enumerate(topics):
            row = i // 3
            col = i % 3
            
            # Topic button frame
            topic_frame = tk.Frame(topics_frame, bg=TOPIC_COLORS[topic], bd=0, 
                                   highlightthickness=2, highlightbackground=TOPIC_COLORS[topic])
            topic_frame.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
            
            # Inner frame for better visual
            inner_frame = tk.Frame(topic_frame, bg=CARD_BG, bd=0)
            inner_frame.pack(padx=2, pady=2, fill="both", expand=True)
            
            # Center content
            inner_frame.grid_rowconfigure(0, weight=1)
            inner_frame.grid_rowconfigure(1, weight=1)
            inner_frame.grid_rowconfigure(2, weight=1)
            inner_frame.grid_columnconfigure(0, weight=1)
            
            # Topic name (wrap long names)
            display_topic = topic
            if len(display_topic) > 15:
                display_topic = display_topic.replace(" ", "\n")
            
            tk.Label(inner_frame, text=display_topic, font=self.f_heading,
                    bg=CARD_BG, fg=TOPIC_COLORS[topic], wraplength=150).grid(row=1, column=0)
            
            # Question count
            q_count = len(QUESTIONS_BY_TOPIC[topic])
            tk.Label(inner_frame, text=f"{q_count} questions", font=self.f_small,
                    bg=CARD_BG, fg=TEXT_DIM).grid(row=2, column=0)
            
            # Bind click event
            topic_frame.bind("<Button-1>", lambda e, t=topic: self._select_topic(t))
            inner_frame.bind("<Button-1>", lambda e, t=topic: self._select_topic(t))
            for child in inner_frame.winfo_children():
                child.bind("<Button-1>", lambda e, t=topic: self._select_topic(t))
            
            # Hover effect
            topic_frame.bind("<Enter>", lambda e, f=topic_frame, t=topic: f.config(highlightbackground=TOPIC_COLORS[t]))
            topic_frame.bind("<Leave>", lambda e, f=topic_frame, t=topic: f.config(highlightbackground=TOPIC_COLORS[t]))
            
            self.topic_buttons.append(topic_frame)
        
        # ── Stats ────────────────────────────────────────────
        stats_frame = tk.Frame(content_frame, bg=BG)
        stats_frame.grid(row=4, column=0, pady=10)
        
        total_questions = sum(len(q) for q in QUESTIONS_BY_TOPIC.values())
        tk.Label(stats_frame, text=f"📚 Total Questions Available: {total_questions}",
                font=self.f_body, bg=BG, fg=TEXT_DIM).pack()
        
        # ── Back to Main Menu Button ─────────────────────────
        button_frame = tk.Frame(content_frame, bg=BG)
        button_frame.grid(row=5, column=0, pady=10)
        
        back_btn = tk.Button(button_frame, text="🏠  MAIN MENU",
                            font=self.f_heading, bg=CARD_BG, fg=TEXT_DARK,
                            activebackground=BTN_HOVER, activeforeground=TEXT_WHITE,
                            bd=0, padx=30, pady=10, cursor="hand2", relief="flat",
                            command=self._show_splash,
                            highlightthickness=1, highlightbackground=CARD_BORDER)
        back_btn.pack()

    def _select_topic(self, topic):
        self.selected_topic = topic
        self._show_splash_with_topic()

    def _show_splash_with_topic(self):
        self._clear()
        self._current_screen = "topic_splash"
        
        # Main container with scrollbar
        main_canvas, main_frame = self._create_scrollable_frame()
        
        # ── Content with responsive layout ──────────────────
        content_frame = tk.Frame(main_frame, bg=BG)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure grid weights for responsive layout
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_rowconfigure(0, weight=0)  # Topic badge
        content_frame.grid_rowconfigure(1, weight=0)  # Title
        content_frame.grid_rowconfigure(2, weight=0)  # Info line
        content_frame.grid_rowconfigure(3, weight=0)  # Difficulty legend
        content_frame.grid_rowconfigure(4, weight=0)  # Description
        content_frame.grid_rowconfigure(5, weight=1)  # Stats cards
        content_frame.grid_rowconfigure(6, weight=0)  # Buttons
        
        # ── Topic Badge ────────────────────────────────────
        badge_frame = tk.Frame(content_frame, bg=BG)
        badge_frame.grid(row=0, column=0, pady=(10, 5))
        
        # Responsive badge size
        badge_size = min(120, int(self.window_width * 0.12))
        
        canvas = tk.Canvas(badge_frame, bg=BG, bd=0, highlightthickness=0,
                          width=badge_size, height=badge_size)
        canvas.pack()
        canvas.create_oval(5, 5, badge_size-5, badge_size-5, 
                          fill=CARD_BG, outline=TOPIC_COLORS[self.selected_topic], width=3)
        
        emoji_size = int(badge_size * 0.4)
        canvas.create_text(badge_size//2, badge_size//2, text="📚", 
                          font=font.Font(size=emoji_size), 
                          fill=TOPIC_COLORS[self.selected_topic])
        
        # ── Title ──────────────────────────────────────────
        title_frame = tk.Frame(content_frame, bg=BG)
        title_frame.grid(row=1, column=0, pady=5)
        
        # Handle long topic names
        topic_text = self.selected_topic.upper()
        if len(topic_text) > 15:
            topic_text = topic_text.replace(" ", "\n")
        
        tk.Label(title_frame, text=topic_text, font=self.f_title, 
                bg=BG, fg=TOPIC_COLORS[self.selected_topic], wraplength=500).pack()
        tk.Label(title_frame, text="CHALLENGE", font=self.f_title, 
                bg=BG, fg=NEON).pack()
        
        # ── Info Line ──────────────────────────────────────
        info_frame = tk.Frame(content_frame, bg=BG)
        info_frame.grid(row=2, column=0, pady=5)
        
        tk.Label(info_frame, text=f"⚡ {TOTAL_QUESTIONS} Questions   ⏱ {TIME_PER_QUESTION}s each",
                font=self.f_body, bg=BG, fg=TEXT_DIM).pack()
        
        # ── Difficulty Legend ──────────────────────────────
        diff_frame = tk.Frame(content_frame, bg=BG)
        diff_frame.grid(row=3, column=0, pady=5)
        
        for d, c in [("Easy", NEON), ("Medium", WARN), ("Hard", DANGER)]:
            legend_item = tk.Frame(diff_frame, bg=BG)
            legend_item.pack(side="left", padx=10)
            
            color_dot = tk.Canvas(legend_item, bg=BG, bd=0, highlightthickness=0, width=12, height=12)
            color_dot.pack(side="left", padx=(0, 5))
            color_dot.create_oval(2, 2, 10, 10, fill=c, outline="")
            
            tk.Label(legend_item, text=d, font=self.f_small, bg=BG, fg=c).pack(side="left")
        
        # ── Description ────────────────────────────────────
        desc_frame = tk.Frame(content_frame, bg=BG)
        desc_frame.grid(row=4, column=0, pady=10)
        
        tk.Label(desc_frame, 
                text=f"Test your {self.selected_topic} knowledge!\nAnswer quickly for bonus points.",
                font=self.f_body, bg=BG, fg=TEXT_DIM, justify="center").pack()
        
        # ── Stats Cards ────────────────────────────────────
        stats_container = tk.Frame(content_frame, bg=BG)
        stats_container.grid(row=5, column=0, pady=20, sticky="nsew")
        
        # Configure container grid
        for i in range(3):
            stats_container.grid_columnconfigure(i, weight=1, uniform="stats")
        stats_container.grid_rowconfigure(0, weight=1)
        
        topic_questions = len(QUESTIONS_BY_TOPIC[self.selected_topic])
        
        stats_data = [
            ("🎯", "Questions", str(TOTAL_QUESTIONS)),
            ("⏱", "Seconds", str(TIME_PER_QUESTION)),
            ("📚", "Available", str(topic_questions)),
        ]
        
        for i, (icon, label, val) in enumerate(stats_data):
            card = tk.Frame(stats_container, bg=CARD_BG, 
                           highlightthickness=1, highlightbackground=CARD_BORDER)
            card.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")
            
            card.grid_columnconfigure(0, weight=1)
            card.grid_rowconfigure(0, weight=1)
            card.grid_rowconfigure(1, weight=1)
            card.grid_rowconfigure(2, weight=1)
            
            icon_size = self.base_font_size + 8
            tk.Label(card, text=icon, font=font.Font(size=icon_size), 
                    bg=CARD_BG, fg=TEXT_WHITE).grid(row=0, column=0, pady=(10, 5))
            
            tk.Label(card, text=val, font=self.f_heading,
                    bg=CARD_BG, fg=TOPIC_COLORS[self.selected_topic]).grid(row=1, column=0)
            
            tk.Label(card, text=label, font=self.f_small,
                    bg=CARD_BG, fg=TEXT_DIM).grid(row=2, column=0, pady=(5, 10))
        
        # ── Buttons ────────────────────────────────────────
        button_frame = tk.Frame(content_frame, bg=BG)
        button_frame.grid(row=6, column=0, pady=20)
        
        button_padx = min(40, int(self.window_width * 0.03))
        button_pady = min(14, int(self.window_height * 0.015))
        
        start_btn = tk.Button(button_frame, text="▶ START QUIZ",
                             font=self.f_heading, bg=TOPIC_COLORS[self.selected_topic], fg=TEXT_DARK,
                             activebackground=ACCENT2, activeforeground=TEXT_WHITE,
                             bd=0, padx=button_padx, pady=button_pady, cursor="hand2", relief="flat",
                             command=self._start_quiz)
        start_btn.pack(side="left", padx=5)
        
        change_btn = tk.Button(button_frame, text="↺ CHANGE TOPIC",
                              font=self.f_small, bg=CARD_BG, fg=TEXT_DIM,
                              activebackground=BTN_HOVER, activeforeground=TEXT_WHITE,
                              bd=0, padx=button_padx//2, pady=button_pady//2, cursor="hand2", relief="flat",
                              command=self._show_topic_selection,
                              highlightthickness=1, highlightbackground=CARD_BORDER)
        change_btn.pack(side="left", padx=5)
        
        # Pulse animation on start button
        self._pulse_btn(start_btn, 0)

    # ── Splash Screen ──────────────────────────────────────────────────────────
    def _show_splash(self):
        self._clear()
        self._current_screen = "splash"
        self.selected_topic = None
        
        # Main container with scrollbar
        main_canvas, main_frame = self._create_scrollable_frame()
        
        # ── Content with responsive layout ──────────────────
        content_frame = tk.Frame(main_frame, bg=BG)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure grid
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_rowconfigure(0, weight=0)  # Snake
        content_frame.grid_rowconfigure(1, weight=0)  # Title
        content_frame.grid_rowconfigure(2, weight=0)  # Info
        content_frame.grid_rowconfigure(3, weight=1)  # Stats
        content_frame.grid_rowconfigure(4, weight=0)  # Button
        content_frame.grid_rowconfigure(5, weight=0)  # Footer
        
        # ── Snake ──────────────────────────────────────────
        tk.Label(content_frame, text="🐍", font=font.Font(size=self.base_font_size * 4), 
                bg=BG, fg=TEXT_WHITE).grid(row=0, column=0, pady=10)
        
        # ── Title ──────────────────────────────────────────
        title_frame = tk.Frame(content_frame, bg=BG)
        title_frame.grid(row=1, column=0, pady=5)
        
        tk.Label(title_frame, text="PYTHON QUIZ", font=self.f_title, 
                bg=BG, fg=ACCENT2).pack()
        tk.Label(title_frame, text="CHALLENGE", font=self.f_title, 
                bg=BG, fg=NEON).pack()
        
        # ── Decorative line ─────────────────────────────────
        line_frame = tk.Frame(content_frame, bg=BG, height=2)
        line_frame.grid(row=1, column=0, pady=(60, 0))
        
        line_canvas = tk.Canvas(line_frame, bg=BG, bd=0, highlightthickness=0, 
                               height=2, width=int(self.window_width * 0.4))
        line_canvas.pack()
        line_canvas.create_rectangle(0, 0, int(self.window_width * 0.4), 2, fill=ACCENT, outline="")
        
        # ── Info ────────────────────────────────────────────
        info_frame = tk.Frame(content_frame, bg=BG)
        info_frame.grid(row=2, column=0, pady=10)
        
        tk.Label(info_frame, text=f"⚡ {TOTAL_QUESTIONS} Questions per topic   ⏱ {TIME_PER_QUESTION}s each",
                font=self.f_body, bg=BG, fg=TEXT_DIM).pack()
        
        # ── Difficulty Legend ──────────────────────────────
        diff_frame = tk.Frame(info_frame, bg=BG)
        diff_frame.pack(pady=5)
        
        for d, c in [("Easy", NEON), ("Medium", WARN), ("Hard", DANGER)]:
            legend_item = tk.Frame(diff_frame, bg=BG)
            legend_item.pack(side="left", padx=10)
            
            color_dot = tk.Canvas(legend_item, bg=BG, bd=0, highlightthickness=0, width=12, height=12)
            color_dot.pack(side="left", padx=(0, 5))
            color_dot.create_oval(2, 2, 10, 10, fill=c, outline="")
            
            tk.Label(legend_item, text=d, font=self.f_small, bg=BG, fg=c).pack(side="left")
        
        tk.Label(info_frame, 
                text="Choose a topic and test your Python knowledge!\nAnswer quickly for bonus points.",
                font=self.f_body, bg=BG, fg=TEXT_DIM, justify="center").pack(pady=10)
        
        # ── Stats Cards ────────────────────────────────────
        stats_container = tk.Frame(content_frame, bg=BG)
        stats_container.grid(row=3, column=0, pady=20, sticky="nsew")
        
        # Configure container grid
        for i in range(3):
            stats_container.grid_columnconfigure(i, weight=1, uniform="stats")
        stats_container.grid_rowconfigure(0, weight=1)
        
        total_topics = len(QUESTIONS_BY_TOPIC)
        total_questions = sum(len(q) for q in QUESTIONS_BY_TOPIC.values())
        
        stats_data = [
            ("📚", "Topics", str(total_topics)),
            ("⏱", "Seconds", str(TIME_PER_QUESTION)),
            ("🎯", "Total Q", str(total_questions)),
        ]
        
        for i, (icon, label, val) in enumerate(stats_data):
            card = tk.Frame(stats_container, bg=CARD_BG, 
                           highlightthickness=1, highlightbackground=CARD_BORDER)
            card.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")
            
            card.grid_columnconfigure(0, weight=1)
            card.grid_rowconfigure(0, weight=1)
            card.grid_rowconfigure(1, weight=1)
            card.grid_rowconfigure(2, weight=1)
            
            icon_size = self.base_font_size + 8
            tk.Label(card, text=icon, font=font.Font(size=icon_size), 
                    bg=CARD_BG, fg=TEXT_WHITE).grid(row=0, column=0, pady=(10, 5))
            
            tk.Label(card, text=val, font=self.f_heading,
                    bg=CARD_BG, fg=ACCENT2).grid(row=1, column=0)
            
            tk.Label(card, text=label, font=self.f_small,
                    bg=CARD_BG, fg=TEXT_DIM).grid(row=2, column=0, pady=(5, 10))
        
        # ── Choose Topic Button ────────────────────────────
        button_frame = tk.Frame(content_frame, bg=BG)
        button_frame.grid(row=4, column=0, pady=20)
        
        button_padx = min(40, int(self.window_width * 0.03))
        button_pady = min(14, int(self.window_height * 0.015))
        
        topic_btn = tk.Button(button_frame, text="📚  CHOOSE TOPIC",
                             font=self.f_heading, bg=ACCENT, fg=TEXT_DARK,
                             activebackground=ACCENT2, activeforeground=TEXT_WHITE,
                             bd=0, padx=button_padx, pady=button_pady, cursor="hand2", relief="flat",
                             command=self._show_topic_selection)
        topic_btn.pack()
        
        # ── Footer ─────────────────────────────────────────
        footer_frame = tk.Frame(content_frame, bg=BG)
        footer_frame.grid(row=5, column=0, pady=10)
        
        tk.Label(footer_frame, text="Built with Python + Tkinter  •  Good luck! 🚀",
                font=self.f_small, bg=BG, fg=TEXT_DARK).pack()
        
        # Pulse animation on topic button
        self._pulse_btn(topic_btn, 0)
    
    def _create_scrollable_frame(self):
        """Create a scrollable frame container"""
        # Canvas for scrolling
        canvas = tk.Canvas(self, bg=BG, bd=0, highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(self, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Main frame inside canvas
        main_frame = tk.Frame(canvas, bg=BG)
        canvas.create_window((0, 0), window=main_frame, anchor="nw")
        
        def configure_scroll(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            # Update frame width to match canvas
            canvas.itemconfig(1, width=canvas.winfo_width())
        
        main_frame.bind("<Configure>", configure_scroll)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(1, width=e.width))
        
        # Bind mousewheel for scrolling
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        return canvas, main_frame

    def _pulse_btn(self, btn, step):
        colors = [ACCENT, ACCENT2, "#9d4edd", ACCENT2, ACCENT]
        if btn.cget('bg') in colors or btn.cget('bg') == ACCENT:
            btn.config(bg=colors[step % len(colors)])
        self._timer_id = self.after(500, self._pulse_btn, btn, step + 1)

    # ── Quiz Start ─────────────────────────────────────────────────────────────
    def _start_quiz(self):
        if self._timer_id:
            self.after_cancel(self._timer_id)
        
        # Get questions for selected topic
        topic_questions = QUESTIONS_BY_TOPIC[self.selected_topic]
        if len(topic_questions) >= TOTAL_QUESTIONS:
            self.questions = random.sample(topic_questions, TOTAL_QUESTIONS)
        else:
            self.questions = random.choices(topic_questions, k=TOTAL_QUESTIONS)
        
        self.q_index = 0
        self.score = 0
        self._show_question()

    # ── Question Screen ────────────────────────────────────────────────────────
    def _show_question(self):
        self._clear()
        self._lock = False
        self.time_left = TIME_PER_QUESTION
        self._current_screen = "question"

        q_data = self.questions[self.q_index]

        # Main container
        root_frame = tk.Frame(self, bg=BG)
        root_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # ── Top bar ─────────────────────────────────────────
        top = tk.Frame(root_frame, bg=BG)
        top.pack(fill="x", pady=(0, 10))

        tk.Label(top, text=f"Q {self.q_index+1}/{TOTAL_QUESTIONS}",
                 font=self.f_body, bg=BG, fg=TEXT_DIM).pack(side="left")

        topic_label = tk.Label(top, text=f"  {self.selected_topic}  ",
                               font=self.f_diff,
                               bg=TOPIC_COLORS[self.selected_topic], fg=BG)
        topic_label.pack(side="left", padx=8)

        score_lbl = tk.Label(top, text=f"⭐ Score: {self.score}",
                             font=self.f_body, bg=BG, fg=NEON)
        score_lbl.pack(side="right")

        diff = q_data["difficulty"]
        dcol = DIFF_COLORS[diff]
        tk.Label(top, text=f"  {diff}  ", font=self.f_diff,
                 bg=dcol, fg=BG).pack(side="right", padx=8)

        # ── Progress Bar ────────────────────────────────────
        pb_frame = tk.Frame(root_frame, bg=CARD_BORDER, height=4)
        pb_frame.pack(fill="x", pady=(0, 20))
        pct = (self.q_index) / TOTAL_QUESTIONS
        pb_fill = tk.Frame(pb_frame, bg=TOPIC_COLORS[self.selected_topic], height=4)
        pb_fill.place(x=0, y=0, relwidth=pct, relheight=1)

        # ── Timer ───────────────────────────────────────────
        timer_container = tk.Frame(root_frame, bg=BG)
        timer_container.pack(pady=(0, 20))
        
        timer_size = int(min(self.window_width, self.window_height) * 0.08)
        self.timer_canvas = tk.Canvas(timer_container, bg=BG, bd=0,
                                      highlightthickness=0,
                                      width=timer_size, height=timer_size)
        self.timer_canvas.pack()
        
        self.timer_text_id = self.timer_canvas.create_text(
            timer_size//2, timer_size//2,
            text=str(self.time_left),
            font=font.Font(family="Courier New", size=int(timer_size*0.3), weight="bold"),
            fill=NEON
        )
        self._draw_timer_arc(self.time_left, timer_size)

        # ── Question Card ───────────────────────────────────
        qcard = tk.Frame(root_frame, bg=CARD_BG, bd=0,
                         highlightthickness=2,
                         highlightbackground=TOPIC_COLORS[self.selected_topic])
        qcard.pack(fill="x", pady=(0, 20))

        tk.Label(qcard, text=q_data["question"],
                 font=self.f_heading,
                 bg=CARD_BG, fg=TEXT_WHITE,
                 wraplength=int(self.window_width * 0.6),
                 justify="center",
                 pady=20, padx=15).pack(fill="both", expand=True)

        # ── Answer Buttons ──────────────────────────────────
        self.btn_refs = []
        letters = ["A", "B", "C", "D"]

        answers_frame = tk.Frame(root_frame, bg=BG)
        answers_frame.pack(fill="x", pady=(0, 10))

        for idx, opt in enumerate(q_data["options"]):
            row = tk.Frame(answers_frame, bg=BTN_NORMAL,
                           highlightthickness=1, highlightbackground=BTN_BORDER)
            row.pack(fill="x", pady=4)

            lbl = tk.Label(
                row,
                text=letters[idx],
                font=self.f_btn,
                bg=TOPIC_COLORS[self.selected_topic],
                fg=TEXT_WHITE,
                width=2,
                pady=10
            )
            lbl.pack(side="left")

            btn = tk.Label(
                row,
                text=str(opt),
                font=self.f_body,
                bg=BTN_NORMAL,
                fg=TEXT_WHITE,
                pady=12,
                padx=16,
                anchor="w",
                cursor="hand2",
                wraplength=int(self.window_width * 0.5),
            )
            btn.pack(side="left", fill="x", expand=True)

            def on_enter(e, b=btn, r=row):
                if not self._lock:
                    b.configure(bg=BTN_HOVER)
                    r.configure(bg=BTN_HOVER, highlightbackground=ACCENT)

            def on_leave(e, b=btn, r=row):
                if not self._lock:
                    b.configure(bg=BTN_NORMAL)
                    r.configure(bg=BTN_NORMAL, highlightbackground=BTN_BORDER)

            def on_click(e, i=idx):
                self._answer(i)

            for widget in (row, btn, lbl):
                widget.bind("<Enter>", on_enter)
                widget.bind("<Leave>", on_leave)
            btn.bind("<Button-1>", on_click)
            row.bind("<Button-1>", on_click)

            self.btn_refs.append((lbl, btn, row))

        # ── Bottom Hint ─────────────────────────────────────
        self.hint_var = tk.StringVar(value="⚡ Faster answers = more bonus points!")

        tk.Label(root_frame,
                 textvariable=self.hint_var,
                 font=self.f_small,
                 bg=BG,
                 fg=TEXT_DIM).pack(pady=(5, 0))

        self._tick()

    def _draw_timer_arc(self, time_left, timer_size):
        c = self.timer_canvas
        c.delete("arc")
        total = TIME_PER_QUESTION
        angle = (time_left / total) * 360
        
        # Background ring
        c.create_oval(5, 5, timer_size-5, timer_size-5, outline=TEXT_DARK, width=6, tags="arc")
        
        # Colored arc
        if time_left > 10:
            col = NEON
        elif time_left > 5:
            col = WARN
        else:
            col = DANGER
        if angle > 0:
            c.create_arc(5, 5, timer_size-5, timer_size-5, start=90, extent=-angle,
                          outline=col, width=6, style="arc", tags="arc")
        c.itemconfig(self.timer_text_id, text=str(time_left), fill=col)

    def _tick(self):
        if self.time_left > 0:
            timer_size = int(min(self.window_width, self.window_height) * 0.08)
            self._draw_timer_arc(self.time_left, timer_size)
            if self.time_left <= 5:
                self._shake_window(0)
            self.time_left -= 1
            self._timer_id = self.after(1000, self._tick)
        else:
            self._draw_timer_arc(0, int(min(self.window_width, self.window_height) * 0.08))
            self._time_up()

    def _shake_window(self, step):
        if step < 6:
            dx = 4 if step % 2 == 0 else -4
            x = self.winfo_x() + dx
            self.geometry(f"+{x}+{self.winfo_y()}")
            self.after(40, self._shake_window, step + 1)

    # ── Answer Handling ────────────────────────────────────────────────────────
    def _answer(self, idx):
        if self._lock:
            return
        self._lock = True
        if self._timer_id:
            self.after_cancel(self._timer_id)

        q_data = self.questions[self.q_index]
        correct = q_data["answer"]

        bonus = 0
        if idx == correct:
            base = 10
            bonus = int(self.time_left * 0.5)
            self.score += base + bonus
            result_msg = f"✅  Correct! +{base} pts  ⚡ Speed bonus +{bonus} pts"
            result_col = NEON
        else:
            result_msg = "❌  Wrong!"
            result_col = DANGER

        for i, (lbl, btn, row) in enumerate(self.btn_refs):
            for w in (row, btn, lbl):
                w.unbind("<Enter>")
                w.unbind("<Leave>")
                w.unbind("<Button-1>")
            if i == correct:
                btn.config(bg=BTN_CORRECT, fg=TEXT_WHITE)
                row.config(bg=BTN_CORRECT, highlightbackground=NEON)
                lbl.config(bg=NEON, fg=BG)
            elif i == idx and idx != correct:
                btn.config(bg=BTN_WRONG, fg=TEXT_WHITE)
                row.config(bg=BTN_WRONG, highlightbackground=DANGER)
                lbl.config(bg=DANGER, fg=TEXT_WHITE)
            else:
                btn.config(bg=TEXT_DARK, fg=TEXT_DIM)
                row.config(bg=TEXT_DARK, highlightbackground=TEXT_DARK)
                lbl.config(bg=TEXT_DARK, fg=TEXT_DIM)

        self.hint_var.set(result_msg)
        self._flash_timer(result_col, 0)
        self.after(1500, self._next_or_finish)

    def _time_up(self):
        if self._lock:
            return
        self._lock = True
        q_data = self.questions[self.q_index]
        correct = q_data["answer"]
        for i, (lbl, btn, row) in enumerate(self.btn_refs):
            for w in (row, btn, lbl):
                w.unbind("<Enter>")
                w.unbind("<Leave>")
                w.unbind("<Button-1>")
            if i == correct:
                btn.config(bg=BTN_CORRECT, fg=TEXT_WHITE)
                row.config(bg=BTN_CORRECT, highlightbackground=NEON)
                lbl.config(bg=NEON, fg=BG)
            else:
                btn.config(bg=TEXT_DARK, fg=TEXT_DIM)
                row.config(bg=TEXT_DARK, highlightbackground=TEXT_DARK)
                lbl.config(bg=TEXT_DARK, fg=TEXT_DIM)
        self.hint_var.set("⏰  Time's up! No points awarded.")
        self._flash_timer(DANGER, 0)
        self.after(1600, self._next_or_finish)

    def _flash_timer(self, color, step):
        if step < 6:
            c = color if step % 2 == 0 else BG
            self.timer_canvas.config(bg=c)
            self.after(120, self._flash_timer, color, step + 1)
        else:
            self.timer_canvas.config(bg=BG)

    def _next_or_finish(self):
        self.q_index += 1
        if self.q_index < TOTAL_QUESTIONS:
            self._show_question()
        else:
            self._show_results()

    # ── Results Screen ─────────────────────────────────────────────────────────
    def _show_results(self):
        self._clear()
        self._current_screen = "results"
        
        # Main container with scrollbar
        main_canvas, main_frame = self._create_scrollable_frame()
        
        content_frame = tk.Frame(main_frame, bg=BG)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure grid
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_rowconfigure(0, weight=0)  # Grade circle
        content_frame.grid_rowconfigure(1, weight=0)  # Grade message
        content_frame.grid_rowconfigure(2, weight=0)  # Topic
        content_frame.grid_rowconfigure(3, weight=0)  # Score
        content_frame.grid_rowconfigure(4, weight=0)  # Divider
        content_frame.grid_rowconfigure(5, weight=1)  # Stats
        content_frame.grid_rowconfigure(6, weight=0)  # Progress bar
        content_frame.grid_rowconfigure(7, weight=0)  # Buttons
        content_frame.grid_rowconfigure(8, weight=0)  # Footer

        pct = self.score / (TOTAL_QUESTIONS * 10)

        if pct >= 0.8:
            grade, grade_msg = "S", "PYTHON MASTER! 🏆"
        elif pct >= 0.6:
            grade, grade_msg = "A", "EXCELLENT! 🎉"
        elif pct >= 0.4:
            grade, grade_msg = "B", "GOOD JOB! 👍"
        elif pct >= 0.2:
            grade, grade_msg = "C", "KEEP PRACTICING! 📚"
        else:
            grade, grade_msg = "D", "BETTER LUCK NEXT TIME 💪"

        grade_col = TOPIC_COLORS[self.selected_topic]

        # ── Grade Circle ────────────────────────────────────
        circle_frame = tk.Frame(content_frame, bg=BG)
        circle_frame.grid(row=0, column=0, pady=10)
        
        circle_size = min(150, int(self.window_width * 0.15))
        self.result_canvas = tk.Canvas(circle_frame, bg=BG, bd=0, highlightthickness=0,
                                      width=circle_size, height=circle_size)
        self.result_canvas.pack()
        self.result_canvas.create_oval(5, 5, circle_size-5, circle_size-5, 
                                      fill=CARD_BG, outline=grade_col, width=4)
        self.result_canvas.create_text(circle_size//2, circle_size//2, text=grade,
                                      font=font.Font(family="Courier New", size=int(circle_size*0.4), weight="bold"),
                                      fill=grade_col)

        # ── Grade Message ───────────────────────────────────
        tk.Label(content_frame, text=grade_msg, font=self.f_title, 
                bg=BG, fg=grade_col, wraplength=500).grid(row=1, column=0, pady=5)
        
        # ── Topic ───────────────────────────────────────────
        tk.Label(content_frame, text=self.selected_topic, font=self.f_heading, 
                bg=BG, fg=grade_col).grid(row=2, column=0, pady=5)

        # ── Score ───────────────────────────────────────────
        score_frame = tk.Frame(content_frame, bg=BG)
        score_frame.grid(row=3, column=0, pady=10)
        
        tk.Label(score_frame, text=f"SCORE:  {self.score}",
                font=self.f_big, bg=BG, fg=TEXT_WHITE).pack()
        tk.Label(score_frame, text=f"out of approximately {TOTAL_QUESTIONS * 10} (base) + speed bonuses",
                font=self.f_small, bg=BG, fg=TEXT_DIM, wraplength=400).pack()

        # ── Divider ─────────────────────────────────────────
        divider_frame = tk.Frame(content_frame, bg=BG, height=2)
        divider_frame.grid(row=4, column=0, pady=10)
        
        divider_canvas = tk.Canvas(divider_frame, bg=BG, bd=0, highlightthickness=0,
                                  height=2, width=int(self.window_width * 0.5))
        divider_canvas.pack()
        divider_canvas.create_rectangle(0, 0, int(self.window_width * 0.5), 2, fill=CARD_BORDER, outline="")

        # ── Stats Cards ────────────────────────────────────
        stats_container = tk.Frame(content_frame, bg=BG)
        stats_container.grid(row=5, column=0, pady=20, sticky="nsew")
        
        for i in range(3):
            stats_container.grid_columnconfigure(i, weight=1, uniform="stats")
        stats_container.grid_rowconfigure(0, weight=1)
        
        stats = [
            ("🎯", "Questions", str(TOTAL_QUESTIONS)),
            ("⭐", "Your Score", str(self.score)),
            ("📊", "Percentage", f"{int(pct*100)}%"),
        ]
        
        for i, (icon, label, val) in enumerate(stats):
            card = tk.Frame(stats_container, bg=CARD_BG, 
                           highlightthickness=1, highlightbackground=CARD_BORDER)
            card.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")
            
            card.grid_columnconfigure(0, weight=1)
            card.grid_rowconfigure(0, weight=1)
            card.grid_rowconfigure(1, weight=1)
            card.grid_rowconfigure(2, weight=1)
            
            icon_size = self.base_font_size + 8
            tk.Label(card, text=icon, font=font.Font(size=icon_size), 
                    bg=CARD_BG, fg=TEXT_WHITE).grid(row=0, column=0, pady=(10, 5))
            
            tk.Label(card, text=val, font=self.f_heading,
                    bg=CARD_BG, fg=grade_col).grid(row=1, column=0)
            
            tk.Label(card, text=label, font=self.f_small,
                    bg=CARD_BG, fg=TEXT_DIM).grid(row=2, column=0, pady=(5, 10))

        # ── Progress Bar ────────────────────────────────────
        progress_frame = tk.Frame(content_frame, bg=BG)
        progress_frame.grid(row=6, column=0, pady=10)
        
        tk.Label(progress_frame, text="Score Progress", font=self.f_small, 
                bg=BG, fg=TEXT_DIM).pack(anchor="w")
        
        bar_width = int(self.window_width * 0.5)
        bar_container = tk.Frame(progress_frame, bg=CARD_BG, height=20, width=bar_width)
        bar_container.pack(pady=2)
        bar_container.pack_propagate(False)
        
        bar_fill_width = int(bar_width * min(pct, 1.0))
        bar_fill = tk.Frame(bar_container, bg=grade_col, height=20, width=bar_fill_width)
        bar_fill.place(x=0, y=0)
        
        tk.Label(progress_frame, text=f"{int(pct*100)}%", font=self.f_small, 
                bg=BG, fg=grade_col).pack(anchor="e")

        # ── Buttons ─────────────────────────────────────────
        button_frame = tk.Frame(content_frame, bg=BG)
        button_frame.grid(row=7, column=0, pady=20)
        
        button_padx = min(30, int(self.window_width * 0.02))
        button_pady = min(12, int(self.window_height * 0.015))
        
        play_again_btn = tk.Button(button_frame, text="🔁 PLAY AGAIN",
                                   font=self.f_heading, bg=grade_col, fg=TEXT_DARK,
                                   activebackground=ACCENT2, activeforeground=TEXT_WHITE,
                                   bd=0, padx=button_padx, pady=button_pady, cursor="hand2", relief="flat",
                                   command=self._start_quiz)
        play_again_btn.pack(side="left", padx=5)
        
        new_topic_btn = tk.Button(button_frame, text="📚 NEW TOPIC",
                                  font=self.f_heading, bg=CARD_BG, fg=TEXT_DARK,
                                  activebackground=BTN_HOVER, activeforeground=TEXT_WHITE,
                                  bd=0, padx=button_padx, pady=button_pady, cursor="hand2", relief="flat",
                                  command=self._show_topic_selection,
                                  highlightthickness=1, highlightbackground=CARD_BORDER)
        new_topic_btn.pack(side="left", padx=5)

        # ── Footer ─────────────────────────────────────────
        tk.Label(content_frame, text="🐍 Python Quiz Challenge",
                font=self.f_small, bg=BG, fg=TEXT_DARK).grid(row=8, column=0, pady=10)

        # Animate the grade circle
        self._animate_score_circle(self.result_canvas, grade_col, circle_size, 0)

    def _animate_score_circle(self, canvas, color, size, step):
        if step < 8:
            c = color if step % 2 == 0 else BG
            canvas.create_oval(5, 5, size-5, size-5, outline=c, width=4, fill="")
            self.after(180, self._animate_score_circle, canvas, color, size, step + 1)

    # ── Utilities ──────────────────────────────────────────────────────────────
    def _clear(self):
        if self._timer_id:
            self.after_cancel(self._timer_id)
            self._timer_id = None
        for widget in self.winfo_children():
            widget.destroy()

    def _center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - self.window_width) // 2
        y = (self.winfo_screenheight() - self.window_height) // 2
        self.geometry(f"{self.window_width}x{self.window_height}+{x}+{y}")
    
    def _on_resize(self, event):
        if event.widget == self and event.width > 0 and event.height > 0:
            # Update window dimensions
            self.window_width = event.width
            self.window_height = event.height
            self._scale_fonts()
            
            # Refresh current screen if needed
            if hasattr(self, '_current_screen'):
                if self._current_screen == "splash":
                    self._show_splash()
                elif self._current_screen == "topic_selection":
                    self._show_topic_selection()
                elif self._current_screen == "topic_splash" and self.selected_topic:
                    self._show_splash_with_topic()
                elif self._current_screen == "question" and self.questions:
                    # Don't refresh question screen during active quiz
                    pass
                elif self._current_screen == "results":
                    self._show_results()


if __name__ == "__main__":
    app = PythonQuiz()
    app.mainloop()