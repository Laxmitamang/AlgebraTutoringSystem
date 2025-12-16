import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

os.environ['TK_SILENCE_DEPRECATION'] = '1'


class SimpleAlgebraTutor:
    def __init__(self, root):
        self.root = root
        self.root.title("Algebra Tutor")

        # Make window bigger
        self.root.geometry("700x600")

        # Variables
        self.problems = {}
        self.current_problem = None
        self.current_topic = ""
        self.current_index = 0

        # Load problems
        print("Loading problems...")
        self.load_problems()

        # Build UI - SIMPLE PACK ONLY
        self.build_simple_ui()

        # Load first topic
        if self.problems:
            self.load_first_topic()

    def load_problems(self):
        try:
            with open('algebra_problems.json', 'r') as f:
                data = json.load(f)
            self.problems = data.get('topics', {})
            print(f"Loaded {len(self.problems)} topics")
        except Exception as e:
            print(f"Error: {e}")
            self.problems = {}

    def build_simple_ui(self):
        """Build UI using only pack() - no grid"""

        # TITLE - PACK AT TOP
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        title_frame.pack(side=tk.TOP, fill=tk.X)

        title = tk.Label(title_frame,
                         text="Algebra Intelligent Tutoring System",
                         font=("Arial", 20, "bold"),
                         bg="#2c3e50",
                         fg="white")
        title.pack(pady=20)

        # MAIN CONTENT AREA - EXPANDS
        main_frame = tk.Frame(self.root, bg="white")
        main_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=20, pady=10)

        # TOPIC SELECTION - PACK AT TOP OF MAIN FRAME
        topic_label = tk.Label(main_frame,
                               text="SELECT TOPIC:",
                               font=("Arial", 12, "bold"),
                               bg="white")
        topic_label.pack(anchor=tk.W, pady=(0, 5))

        # DROPDOWN
        self.topic_var = tk.StringVar()
        topics = list(self.problems.keys()) if self.problems else ["No topics"]

        self.combo = ttk.Combobox(main_frame,
                                  textvariable=self.topic_var,
                                  values=topics,
                                  state="readonly",
                                  width=40,
                                  font=("Arial", 11))
        self.combo.pack(fill=tk.X, pady=(0, 20))
        self.combo.bind("<<ComboboxSelected>>", self.on_topic_select)

        # PROBLEM DISPLAY - WITH BORDER AND SCROLL
        problem_container = tk.Frame(main_frame,
                                     relief=tk.GROOVE,
                                     borderwidth=2,
                                     bg="white")
        problem_container.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        # Problem text with scrollbar
        problem_frame = tk.Frame(problem_container, bg="white")
        problem_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.problem_text = tk.Text(problem_frame,
                                    font=("Arial", 14),
                                    wrap=tk.WORD,
                                    height=6,
                                    bg="#f9f9f9",
                                    relief=tk.FLAT)
        self.problem_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.problem_text.insert("1.0", "Please select a topic from the dropdown above.")
        self.problem_text.config(state="disabled")

        scrollbar = tk.Scrollbar(problem_frame, command=self.problem_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.problem_text.config(yscrollcommand=scrollbar.set)

        # ANSWER INPUT - PACK BELOW PROBLEM
        answer_frame = tk.Frame(main_frame, bg="white")
        answer_frame.pack(fill=tk.X, pady=(0, 15))

        answer_label = tk.Label(answer_frame,
                                text="YOUR ANSWER:",
                                font=("Arial", 12, "bold"),
                                bg="white")
        answer_label.pack(side=tk.LEFT, padx=(0, 10))

        self.answer_var = tk.StringVar()
        self.answer_entry = tk.Entry(answer_frame,
                                     textvariable=self.answer_var,
                                     font=("Arial", 12),
                                     width=40,
                                     bg="#f0f0f0")
        self.answer_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=5)

        # HINT AREA - PACK BELOW ANSWER
        self.hint_label = tk.Label(main_frame,
                                   text="",
                                   font=("Arial", 10, "italic"),
                                   fg="blue",
                                   bg="white",
                                   wraplength=600,
                                   justify=tk.LEFT)
        self.hint_label.pack(fill=tk.X, pady=(0, 20))

        # BUTTONS - PACK AT BOTTOM OF MAIN FRAME
        button_frame = tk.Frame(main_frame, bg="white")
        button_frame.pack(pady=(0, 20))

        # Button 1
        btn1 = tk.Button(button_frame,
                         text="CHECK ANSWER",
                         command=self.check_answer,
                         bg="#4CAF50",
                         fg="white",
                         font=("Arial", 11, "bold"),
                         width=15,
                         height=2)
        btn1.pack(side=tk.LEFT, padx=5)

        # Button 2
        btn2 = tk.Button(button_frame,
                         text="SHOW HINT",
                         command=self.show_hint,
                         bg="#2196F3",
                         fg="white",
                         font=("Arial", 11, "bold"),
                         width=15,
                         height=2)
        btn2.pack(side=tk.LEFT, padx=5)

        # Button 3
        btn3 = tk.Button(button_frame,
                         text="NEXT PROBLEM",
                         command=self.next_problem,
                         bg="#FF9800",
                         fg="white",
                         font=("Arial", 11, "bold"),
                         width=15,
                         height=2)
        btn3.pack(side=tk.LEFT, padx=5)

        # STATUS BAR - PACK AT BOTTOM OF WINDOW
        status_frame = tk.Frame(self.root, bg="#333", height=40)
        status_frame.pack(side=tk.BOTTOM, fill=tk.X)

        self.status_var = tk.StringVar(value="Ready")
        status_label = tk.Label(status_frame,
                                textvariable=self.status_var,
                                font=("Arial", 10),
                                bg="#333",
                                fg="white")
        status_label.pack(side=tk.LEFT, padx=10, pady=10)

    def load_first_topic(self):
        if self.problems:
            topics = list(self.problems.keys())
            self.topic_var.set(topics[0])
            self.current_topic = topics[0]
            self.current_index = 0
            self.load_current_problem()

    def on_topic_select(self, event):
        selected = self.topic_var.get()
        if selected in self.problems:
            self.current_topic = selected
            self.current_index = 0
            self.load_current_problem()

    def load_current_problem(self):
        if self.current_topic in self.problems:
            problems = self.problems[self.current_topic]
            if problems and self.current_index < len(problems):
                self.current_problem = problems[self.current_index]

                # Update problem text
                self.problem_text.config(state="normal")
                self.problem_text.delete("1.0", tk.END)
                self.problem_text.insert("1.0", self.current_problem.get("problem", ""))
                self.problem_text.config(state="disabled")

                # Clear fields
                self.answer_var.set("")
                self.hint_label.config(text="")

                # Update status
                total = len(problems)
                current = self.current_index + 1
                self.status_var.set(f"{self.current_topic} - Problem {current} of {total}")

    def check_answer(self):
        if not self.current_problem:
            messagebox.showinfo("No Problem", "Select a topic first!")
            return

        user_answer = self.answer_var.get().strip()
        correct = str(self.current_problem.get("answer", "")).strip()

        if not user_answer:
            self.status_var.set("Please enter an answer")
            return

        if user_answer == correct:
            self.status_var.set("✅ Correct!")
        else:
            self.status_var.set("❌ Try again")

    def show_hint(self):
        if not self.current_problem:
            messagebox.showinfo("No Problem", "Select a topic first!")
            return

        hint = self.current_problem.get("hint", "No hint available")
        self.hint_label.config(text=f"💡 Hint: {hint}")

    def next_problem(self):
        if not self.current_topic:
            messagebox.showinfo("No Topic", "Select a topic first!")
            return

        if self.current_topic in self.problems:
            problems = self.problems[self.current_topic]
            if problems:
                self.current_index = (self.current_index + 1) % len(problems)
                self.load_current_problem()


def main():
    root = tk.Tk()

    # Center window
    root.update_idletasks()
    width = 700
    height = 600
    x = (root.winfo_screenwidth() - width) // 2
    y = (root.winfo_screenheight() - height) // 2
    root.geometry(f"{width}x{height}+{x}+{y}")

    # Create app
    app = SimpleAlgebraTutor(root)

    # Start
    root.mainloop()


if __name__ == "__main__":
    main()