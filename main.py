import sys
from game.engine import run

if __name__ == "__main__":
    seed = None
    if len(sys.argv) == 2:
        try:
            seed = int(sys.argv[1])
        except ValueError:
            seed = None
    run(seed=seed)