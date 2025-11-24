import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from game.engine import GameSession

class MoniacWidget:
    def __init__(self, root):
        self.root = root
        root.title("MONIAC Widget (Terminal Simulator)")

        # Output area
        self.text = ScrolledText(root, width=90, height=28)
        self.text.pack(fill=tk.BOTH, expand=True)

        # Command entry
        self.entry = tk.Entry(root)
        self.entry.pack(fill=tk.X)
        self.entry.bind("<Return>", self.on_enter)  # <-- FIXED: actual characters, not HTML entities

        # Game session (shared logic with CLI)
        self.session = GameSession()
        self.write(self.session.header())
        self.write("Type commands: adjust [VAR] [AMT], myth, status, finish, quit\n")

        # after: self.session = GameSession()
        import inspect, game.engine as engine
        self.write(f"[DEBUG] {getattr(engine, 'ENGINE_VERSION', 'no version stamp')}") 
        self.write(f"[DEBUG] engine.py: {inspect.getsourcefile(engine.run)}")

        # Toolbar: common actions
        bar = tk.Frame(root)
        bar.pack(fill=tk.X)
        for label, cmd in [("Status", "status"), ("Myth", "myth"), ("Finish", "finish")]:
            tk.Button(bar, text=label, command=lambda c=cmd: self.run_cmd(c)).pack(
                side=tk.LEFT, padx=4, pady=4
            )

        # Quick Adjust presets (optional)
        preset_bar = tk.Frame(root)
        preset_bar.pack(fill=tk.X)

        presets = [
            ("Trust -15", "adjust trust -15"),
            ("Oversight +20", "adjust oversight 20"),
            ("Savings +5", "adjust savings 5"),
        ]
        for label, cmd in presets:
            tk.Button(preset_bar, text=label, command=lambda c=cmd: self.run_cmd(c)).pack(
                side=tk.LEFT, padx=4, pady=4
            )

    # --- helpers ---
    def write(self, s: str):
        self.text.insert(tk.END, s + "\n")
        self.text.see(tk.END)

    def run_cmd(self, cmd: str):
        out = self.session.process_command(cmd)
        self.write(f"> {cmd}\n{out}\n")  # <-- FIXED: uses ">" not "&gt;"
        if self.session.finished:
            self.entry.config(state=tk.DISABLED)

    def on_enter(self, event=None):
        cmd = self.entry.get().strip()
        self.entry.delete(0, tk.END)
        self.run_cmd(cmd)

if __name__ == "__main__":
    root = tk.Tk()
    app = MoniacWidget(root)
    root.mainloop()