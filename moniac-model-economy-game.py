
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MONIAC Simulator Game (single-file edition)

Lightweight patches:
 - Myth deck implemented (random draw, multi-variable effects)
 - Outcome tolerances (±5 by default)
 - Consistent `finish` command (no real timer; time references are flavor)
"""
import random

# Lore & visual metaphors ------------------------------------------------------
def display_lore_intro():
    lore_text = """
🧪 The Alchemical Engine of the Commons
In the age of steam and speculation, when cities pulsed with copper veins and glass lungs,
a machine was built to mirror the soul of a nation. It drank beer, bled sand, and wept bubble-tea —
each fluid a cipher for the forces that shaped society: Trust, Oversight, Productivity, and Savings.
You are now its steward. Tend the flows. Decode the myths. Keep the system alive.
"""
    print(lore_text)

# Visual metaphor setup (used for flavorful prints on adjust/myth)
ECO_VARS_META = {
    "trust": {
        "fluid": "Bubble-tea",
        "color": "#A3D5D3",
        "pulse": "gentle ripple",
        "sound": "soft bubbling",
    },
    "oversight": {
        "fluid": "Sand",
        "color": "#C2B280",
        "pulse": "slow trickle",
        "sound": "grainy shift",
    },
    "productivity": {
        "fluid": "Beer",
        "color": "#F4C542",
        "pulse": "frothy surge",
        "sound": "fizz pop",
    },
    "savings": {
        "fluid": "Ink",
        "color": "#1A1A1A",
        "pulse": "steady drip",
        "sound": "ink blot",
    },
}

def setup_visual_metaphor():
    print("Initializing MONIAC Widget Visuals...\n")
    for var, props in ECO_VARS_META.items():
        print(f"{var.capitalize()}:")
        print(f"  Fluid Type: {props['fluid']}")
        print(f"  Color: {props['color']}")
        print(f"  Pulse Animation: {props['pulse']}")
        print(f"  Sound Cue: {props['sound']}\n")

# Scenarios --------------------------------------------------------------------
SCENARIOS = [
    {
        "name": "The Zeppelin Gambit",
        "setup": "Baron V. floods the market with speculative tech. Trust is low, oversight is needed.",
        "success_commands": [("adjust trust", -15), ("adjust oversight", 20), ("adjust savings", 5)],
        "success_outcome": "Baron V. is grounded by regulatory fog. Citizens regain trust. The tech bubble deflates gently.",
        "failure_outcome": "Baron V. ascends unchecked. The tech bubble bursts. Citizens lose faith in the system.",
    },
    {
        "name": "The Apprentice Surge",
        "setup": "A wave of apprentices boosts productivity but strains oversight.",
        "success_commands": [("adjust productivity", 20), ("adjust oversight", -10), ("adjust trust", 10)],
        "success_outcome": "Apprentices organize into guilds. Oversight stabilizes. Baron V. loses influence in education markets.",
        "failure_outcome": "Oversight collapses. Apprentices riot. Baron V. privatizes the guilds.",
    },
    {
        "name": "The Pie Panic",
        "setup": "Savings collapse. Citizens demand redistribution.",
        "success_commands": [("adjust savings", -25), ("adjust oversight", 15), ("adjust productivity", 10), ("adjust trust", 5)],
        "success_outcome": "The pie is rebalanced. Citizens cheer. Baron V. is forced to issue a public apology from his zeppelin.",
        "failure_outcome": "Savings vanish. Citizens revolt. Baron V. profits from the chaos.",
    },
    {
        "name": "The Myth of the Machine",
        "setup": "A myth card reveals a forgotten economic truth.",
        "success_commands": [("adjust productivity", -10), ("adjust trust", 15), ("adjust oversight", 5)],
        "success_outcome": "The myth inspires reform. AI systems are repurposed for public good. Baron V. retreats to write poetry.",
        "failure_outcome": "The myth is ignored. AI systems dominate. Baron V. becomes Minister of Dreams.",
    },
    {
        "name": "The Stabilizer’s Dilemma",
        "setup": "A stabilizer tool is offered — but it may reduce innovation.",
        "success_commands": [("adjust oversight", 20), ("adjust productivity", -15), ("adjust trust", 10)],
        "success_outcome": "Stability returns. Citizens feel safe. Baron V. is seen drifting away, muttering about 'disruption.'",
        "failure_outcome": "Innovation stalls. Citizens grow restless. Baron V. launches a new startup: SoulPredict™.",
    },
]

# Myth deck --------------------------------------------------------------------
MYTH_DECK = [
    {"name": "SoulPredict™",      "effect": {"trust": -10}},
    {"name": "Apprentice Surge",  "effect": {"productivity": +15, "oversight": -10}},
    {"name": "SteamChainGPT",     "effect": {"productivity": +10, "trust": -5}},
    {"name": "Fog-as-a-Service",  "effect": {"oversight": -12}},
    {"name": "Sentient Toasters", "effect": {"trust": +5, "productivity": -5}},
    {"name": "Eternal Beta",      "effect": {"productivity": -8, "oversight": -5}},
]

# Economy state ----------------------------------------------------------------
ECONOMY = {
    "savings": 50,
    "trust": 50,
    "productivity": 50,
    "oversight": 50,
}

# Tolerance for success checks (± value)
TOL = 5

# Helpers ----------------------------------------------------------------------
def print_status(economy):
    print("\n📊 Current Economy Status:")
    for key, value in economy.items():
        print(f" {key.upper()}: {value}")

def apply_myth(economy):
    card = random.choice(MYTH_DECK)
    print("\n🃏 You draw a myth card...")
    print(f" {card['name']}")
    for var, delta in card["effect"].items():
        economy[var] += delta
        # small flavor echo based on metaphors
        flavor = ECO_VARS_META.get(var, {}).get("pulse", "")
        print(f"  {var.capitalize()} changed by {delta}. ({flavor})")

def evaluate_outcome(scenario, economy, tol=TOL):
    """Return True if economy meets scenario success deltas within tolerance."""
    success = True
    for var, amt in scenario["success_commands"]:
        var_name = var.split()[1]  # e.g., 'adjust trust' -> 'trust'
        expected = economy[var_name] - amt
        actual = economy[var_name]
        if (amt > 0 and actual < expected - tol) or (amt < 0 and actual > expected + tol):
            success = False
            break
    print("\n🎭 Outcome:")
    if success:
        print(scenario["success_outcome"])
        print("🏆 Citizens everywhere salute your service.")
    else:
        print(scenario["failure_outcome"])
        print("💥 The system trembles. Try again.")
    return success

def grade_outcome(economy):
    score = sum(economy.values())
    if score >= 240:
        return "🏅 Heroic Recovery"
    if score >= 200:
        return "✅ Solid Recovery"
    if score >= 160:
        return "⚠️ Barely Stabilized"
    return "💥 System Trembles"

# Entry ------------------------------------------------------------------------
if __name__ == "__main__":
    display_lore_intro()
    setup_visual_metaphor()

    scenario = random.choice(SCENARIOS)
    print(f"\n🕰️ Scenario: {scenario['name']}")
    print(scenario["setup"])
    print("You have unlimited time (narrative flavor). Redistribute the pie. Stabilize the system.\n")

    while True:
        cmd = input("Enter command (adjust [VAR] [AMT], myth, status, finish, quit): ").strip().lower()
        if cmd == "quit":
            print("Exiting game...")
            break
        elif cmd == "status":
            print_status(ECONOMY)
        elif cmd == "myth":
            apply_myth(ECONOMY)
        elif cmd == "finish":
            print("\n📊 Final Economy Status:")
            for key, value in ECONOMY.items():
                print(f" {key.upper()}: {value}")
            evaluate_outcome(scenario, ECONOMY, tol=TOL)
            print(grade_outcome(ECONOMY))
            break
        elif cmd.startswith("adjust"):
            parts = cmd.split()
            if len(parts) == 3 and parts[1] in ECONOMY:
                try:
                    amt = int(parts[2])
                    ECONOMY[parts[1]] += amt
                    echo = ECO_VARS_META.get(parts[1], {}).get("pulse", "")
                    print(f"{parts[1].capitalize()} adjusted by {amt}. ({echo})")
                except ValueError:
                    print("Invalid amount. Please enter a number.")
            else:
                print("Invalid adjust command. Use: adjust [VAR] [AMT]")
        else:
            print("Unknown command.")