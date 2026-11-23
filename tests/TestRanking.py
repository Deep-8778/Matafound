import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.Records import Records
from src.Ranking import Ranking


def main():

    a = Records()
    a.category = "Wallet"
    a.totalScore = 92

    b = Records()
    b.category = "Wallet"
    b.totalScore = 78

    c = Records()
    c.category = "Wallet"
    c.totalScore = 67
    c.ufScore = 15

    d = Records()
    d.category = "Wallet"
    d.totalScore = 67
    d.ufScore = 20

    e = Records()
    e.category = "Wallet"
    e.totalScore = 42

    matches = [a, b, c, d, e]

    top3 = Ranking.rankMatches(matches)

    print("MataFound Ranking Results:")

    for i, item in enumerate(top3):
        print(
            f"Rank {i + 1}: Score = {item.totalScore}, "
            f"UF = {item.ufScore}"
        )


if __name__ == "__main__":
    main()