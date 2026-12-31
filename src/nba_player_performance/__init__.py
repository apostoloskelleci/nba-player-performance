import time

from tqdm import tqdm


def main() -> None:
    print("Hello from nba-player-performance!")
    for _ in tqdm(range(20)):
        time.sleep(0.05)
    print("Fertig!")
