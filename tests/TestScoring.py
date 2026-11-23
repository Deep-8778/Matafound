import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.Records import Records
from src.Scoring import Scoring


def main():

    # Create lost item
    lost = Records()
    lost.category = "Wallet"
    lost.location = "Library"
    lost.color = "Black"
    lost.date = 20261012
    lost.description = [
        "black", "leather", "wallet"
    ]
    lost.UF = "Red keychain"

    # Perfect match
    found1 = Records()
    found1.category = "Wallet"
    found1.location = "Library"
    found1.color = "Black"
    found1.date = 20261012
    found1.description = [
        "black", "leather", "wallet"
    ]
    found1.UF = "Red keychain"

    # Partial match
    found2 = Records()
    found2.category = "Wallet"
    found2.location = "Library"
    found2.color = "Brown"
    found2.date = 20261014
    found2.description = [
        "leather", "wallet"
    ]
    found2.UF = "Zipper"

    matches = [found1, found2]

    scoring = Scoring()
    results = scoring.Scorer(matches, lost)

    for i, item in enumerate(results):

        print("\nFound Item", i + 1)

        print("Location:", item.locationScore)
        print("Color:", item.colorScore)
        print("Date:", item.dateScore)
        print(f"Description: {item.descriptionScore:.2f}%")
        print(f"Unique Features: {item.ufScore:.2f}%")

        print(f"TOTAL: {item.totalScore:.2f}%")


if __name__ == "__main__":
    main()