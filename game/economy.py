from typing import Dict
from .models import Economy  # import the type alias so annotations resolve

# Tolerance for success checks (± value)
TOL = 5

# Flavor metadata for variables (for small echo lines, optional)
ECO_VARS_META: Dict[str, Dict[str, str]] = {
    "trust": {"pulse": "gentle ripple"},
    "oversight": {"pulse": "slow trickle"},
    "productivity": {"pulse": "frothy surge"},
    "savings": {"pulse": "steady drip"},
}

# Myth deck with multi-variable effects
MYTH_DECK = [
    {"name": "SoulPredict™",      "effect": {"trust": -10}},
    {"name": "Apprentice Surge",  "effect": {"productivity": +15, "oversight": -10}},
    {"name": "SteamChainGPT",     "effect": {"productivity": +10, "trust": -5}},
    {"name": "Fog-as-a-Service",  "effect": {"oversight": -12}},
    {"name": "Sentient Toasters", "effect": {"trust": +5, "productivity": -5}},
    {"name": "Eternal Beta",      "effect": {"productivity": -8, "oversight": -5}},
]

def new_economy() -> Economy:
    return {"savings": 50, "trust": 50, "productivity": 50, "oversight": 50}

def adjust(economy: Economy, var: str, amt: int) -> int:
    if var not in economy:
        raise KeyError(f"Unknown variable: {var}")
    economy[var] += amt
    return economy[var]

def draw_myth(economy: Economy):
    card = MYTH_DECK[int(len(MYTH_DECK) * __import__("random").random())]  # simple random choice without import clutter
    for var, delta in card["effect"].items():
        economy[var] += delta
    return card

def evaluate_outcome(scenario, economy: Economy, tol: int = TOL) -> bool:
    success = True
    for var, amt in scenario.success_commands:
        var_name = var.split()[1]
        expected = economy[var_name] - amt
        actual = economy[var_name]
        if (amt > 0 and actual < expected - tol) or (amt < 0 and actual > expected + tol):
            success = False
            break
    return success

def grade_outcome(economy: Economy) -> str:
    score = sum(economy.values())
    if score >= 240:
        return "🏅 Heroic Recovery"
    if score >= 200:
        return "✅ Solid Recovery"
    if score >= 160:
        return "⚠️ Barely Stabilized"
    return "💥 System Trembles"