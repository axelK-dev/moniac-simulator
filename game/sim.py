import random
from .economy import new_economy, draw_myth, evaluate_outcome, grade_outcome, TOL
from .scenarios import SCENARIOS

def run_once(seed=None):
    if seed is not None:
        random.seed(seed)
    economy = new_economy()
    scenario = random.choice(SCENARIOS)
    # Simple policy: myth → apply the scenario's intended commands
    draw_myth(economy)
    for var, amt in scenario.success_commands:
        var_name = var.split()[1]
        economy[var_name] += amt
    success = evaluate_outcome(scenario, economy, tol=TOL)
    grade = grade_outcome(economy)
    return {"scenario": scenario.name, "success": success, "grade": grade, "economy": dict(economy)}

def batch_run(n=50, seed=None):
    if seed is not None:
        random.seed(seed)
    wins = 0
    grades = {}
    for _ in range(n):
        result = run_once()
        wins += 1 if result["success"] else 0
        grades[result["grade"]] = grades.get(result["grade"], 0) + 1
    win_rate = wins / n
    print(f"Batch complete: {n} runs, win_rate={win_rate:.2%}")
    for g, cnt in sorted(grades.items(), key=lambda kv: kv[0]):
        print(f"  {g}: {cnt}")