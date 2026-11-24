import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.Records import Records
from src.ReadFilter import ReadFilter


def main():

    # Sample lost report
    lost = Records()

    lost.category = "Wallet"
    lost.location = "Library"
    lost.color = "Black"
    lost.date = 20261012
    lost.description = [
        "black", "leather", "wallet"
    ]
    lost.UF = "Red keychain"

    reader = ReadFilter()

    # Read found items from CSV
    foundItems = reader.fileReader(
        "../src/data/found_items.csv"
    )

    print("Total found records:", len(foundItems))

    # Apply category and date filters
    matches = reader.filter(lost, foundItems)

    print("Filtered matches:", len(matches))

    for item in matches:
        print(
            item.category + " | "
            + item.location + " | "
            + item.color + " | "
            + str(item.date)
        )


if __name__ == "__main__":
    main()