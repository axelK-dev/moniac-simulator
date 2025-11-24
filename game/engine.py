import random
from .economy import new_economy, adjust, draw_myth, evaluate_outcome, grade_outcome, TOL
from .scenarios import SCENARIOS
from .ui import display_lore_intro, setup_visual_metaphor, print_status, print_outcome

# ---- debug/version stamp ------------------------------------------------------
ENGINE_VERSION = "GameSession v1.2 (2025-11-23)"

class GameSession:
    """Encapsulates one game run so CLI and GUI can share logic."""
    def __init__(self, seed=None):
        if seed is not None:
            random.seed(seed)
        self.economy = new_economy()
        self.scenario = random.choice(SCENARIOS)
        self.finished = False

    def header(self) -> str:
        lines = [display_lore_intro(), setup_visual_metaphor()]
        lines.append(f"\n🕰️ Scenario: {self.scenario.name}")
        lines.append(self.scenario.setup)
        lines.append("You have unlimited time (narrative flavor). Redistribute the pie. Stabilize the system.\n")
        return "\n".join(lines)

    def status(self) -> str:
        return print_status(self.economy)

    def myth(self) -> str:
        card = draw_myth(self.economy)
        lines = ["\n🃏 Myth Card Drawn: " + card['name']]
        for var, delta in card['effect'].items():
            lines.append(f"  {var.capitalize()} changed by {delta}.")
        return "\n".join(lines)

    def apply_adjust(self, var: str, amt: int) -> str:
        adjust(self.economy, var, amt)
        return f"{var.capitalize()} adjusted by {amt}."

    def finish(self) -> str:
        lines = ["\n📊 Final Economy Status:"]
        for key, value in self.economy.items():
            lines.append(f" {key.upper()}: {value}")
        success = evaluate_outcome(self.scenario, self.economy, tol=TOL)
        lines.append(print_outcome(self.scenario, success))
        lines.append(grade_outcome(self.economy))
        self.finished = True
        return "\n".join(lines)

    def process_command(self, cmd: str) -> str:
        cmd = cmd.strip().lower()
        if cmd == "status":
            return self.status()
        if cmd == "myth":
            return self.myth()
        if cmd == "finish":
            return self.finish()
        if cmd.startswith("adjust"):
            parts = cmd.split()
            if len(parts) == 3 and parts[1] in self.economy:
                try:
                    amt = int(parts[2])
                except ValueError:
                    return "Invalid amount. Please enter a number."
                return self.apply_adjust(parts[1], amt)
            return "Invalid adjust command. Use: adjust [VAR] [AMT]"
        if cmd == "quit":
            self.finished = True
            return "Exiting game..."
        return "Unknown command."

# ---- CLI entry point ----------------------------------------------------------
def run(seed=None):
    """
    Entry point for terminal play.
    Prints a version stamp and the absolute path to the loaded engine.py,
    then runs an interactive command loop using the shared GameSession.
    """
    import inspect
    print(f"[DEBUG] {ENGINE_VERSION}")
    print(f"[DEBUG] engine.py: {inspect.getsourcefile(run)}")

    session = GameSession(seed=seed)
    print(session.header())

    while not session.finished:
        cmd = input("Enter command (adjust [VAR] [AMT], myth, status, finish, quit): ")
        out = session.process_command(cmd)
        print(out)
        if session.finished:
            break

# ---- Streamlit/GUI helper -----------------------------------------------------
def process_scenario(scenario, seed=None):
    """Non-blocking helper for GUI: runs one scenario and returns results."""
    if seed is not None:
        random.seed(seed)
    economy = new_economy()
    # Apply scenario success commands
    for var, amt in scenario.success_commands:
        var_name = var.split()[1]
        economy[var_name] += amt
    # Draw one myth card
    draw_myth(economy)
    success = evaluate_outcome(scenario, economy, tol=TOL)
    grade = grade_outcome(economy)
    return {
        "scenario": scenario.name,
        "success": success,
        "grade": grade,
        "economy": economy
    }