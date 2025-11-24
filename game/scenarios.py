from .models import Scenario

SCENARIOS = [
    Scenario(
        name="The Zeppelin Gambit",
        setup="Baron V. floods the market with speculative tech. Trust is low, oversight is needed.",
        success_commands=[("adjust trust", -15), ("adjust oversight", 20), ("adjust savings", 5)],
        success_outcome="Baron V. is grounded by regulatory fog. Citizens regain trust. The tech bubble deflates gently.",
        failure_outcome="Baron V. ascends unchecked. The tech bubble bursts. Citizens lose faith in the system.",
    ),
    Scenario(
        name="The Apprentice Surge",
        setup="A wave of apprentices boosts productivity but strains oversight.",
        success_commands=[("adjust productivity", 20), ("adjust oversight", -10), ("adjust trust", 10)],
        success_outcome="Apprentices organize into guilds. Oversight stabilizes. Baron V. loses influence in education markets.",
        failure_outcome="Oversight collapses. Apprentices riot. Baron V. privatizes the guilds.",
    ),
    Scenario(
        name="The Pie Panic",
        setup="Savings collapse. Citizens demand redistribution.",
        success_commands=[("adjust savings", -25), ("adjust oversight", 15), ("adjust productivity", 10), ("adjust trust", 5)],
        success_outcome="The pie is rebalanced. Citizens cheer. Baron V. is forced to issue a public apology from his zeppelin.",
        failure_outcome="Savings vanish. Citizens revolt. Baron V. profits from the chaos.",
    ),
    Scenario(
        name="The Myth of the Machine",
        setup="A myth card reveals a forgotten economic truth.",
        success_commands=[("adjust productivity", -10), ("adjust trust", 15), ("adjust oversight", 5)],
        success_outcome="The myth inspires reform. AI systems are repurposed for public good. Baron V. retreats to write poetry.",
        failure_outcome="The myth is ignored. AI systems dominate. Baron V. becomes Minister of Dreams.",
    ),
    Scenario(
        name="The Stabilizer's Dilemma",
        setup="A stabilizer tool is offered — but it may reduce innovation.",
        success_commands=[("adjust oversight", 20), ("adjust productivity", -15), ("adjust trust", 10)],
        success_outcome="Stability returns. Citizens feel safe. Baron V. is seen drifting away, muttering about 'disruption.'",
        failure_outcome="Innovation stalls. Citizens grow restless. Baron V. launches a new startup: SoulPredict.",
    ),
]