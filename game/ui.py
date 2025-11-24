from typing import Dict
from .models import Economy

ECO_VARS_META: Dict[str, Dict[str, str]] = {
    "trust": {"fluid": "Bubble-tea", "color": "#A3D5D3", "pulse": "gentle ripple", "sound": "soft bubbling"},
    "oversight": {"fluid": "Sand", "color": "#C2B280", "pulse": "slow trickle", "sound": "grainy shift"},
    "productivity": {"fluid": "Beer", "color": "#F4C542", "pulse": "frothy surge", "sound": "fizz pop"},
    "savings": {"fluid": "Ink", "color": "#1A1A1A", "pulse": "steady drip", "sound": "ink blot"},
}

def display_lore_intro() -> str:
    return (
        "\n🧪 The Alchemical Engine of the Commons\n"
        "You are its steward. Tend the flows. Decode the myths. Keep the system alive.\n"
    )

def setup_visual_metaphor() -> str:
    lines = ["Initializing MONIAC Widget Visuals...\n"]
    for var, props in ECO_VARS_META.items():
        lines.append(f"{var.capitalize()}:")
        lines.append(f"  Fluid Type: {props['fluid']}")
        lines.append(f"  Color: {props['color']}")
        lines.append(f"  Pulse Animation: {props['pulse']}")
        lines.append(f"  Sound Cue: {props['sound']}\n")
    return "\n".join(lines)

def print_status(economy: Economy) -> str:
    lines = ["\n📊 Current Economy Status:"]
    for key, value in economy.items():
        lines.append(f" {key.upper()}: {value}")
    return "\n".join(lines)

def print_outcome(scenario, success: bool) -> str:
    lines = ["\n🎭 Outcome:"]
    if success:
        lines.append(scenario.success_outcome)
        lines.append("🏆 Citizens everywhere salute your service.")
    else:
        lines.append(scenario.failure_outcome)
        lines.append("💥 The system trembles. Try again.")
    return "\n".join(lines)
