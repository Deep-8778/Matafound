
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.Records import Records
from src.ReadFilter import ReadFilter
from src.Scoring import Scoring
from src.Ranking import Ranking

# Create sample records for testing
def create(category, location, color, date,
           description, uf):

    item = Records()

    item.category = category
    item.location = location
    item.color = color
    item.date = date
    item.description = (
        description.split() if description else []
    )
    item.UF = uf

    return item


def main():

    passed = 0
    failed = 0

    def check(name, result):
        nonlocal passed, failed

        if result:
            passed += 1
            print("PASS:", name)
        else:
            failed += 1
            print("FAIL:", name)

    print("=== MataFound V0 Tests ===")

    # Test 1: Perfect match
    lost = create(
        "Wallet", "Library", "Black",
        20261012, "black leather wallet",
        "Red keychain"
    )

    perfect = create(
        "Wallet", "Library", "Black",
        20261012, "black leather wallet",
        "Red keychain"
    )

    scored = Scoring().Scorer([perfect], lost)

    check(
        "Perfect match = 100",
        abs(scored[0].totalScore - 100) < 0.001
    )

    # Test 2: Different category excluded
    phone = create(
        "Phone", "Library", "Black",
        20261012, "black phone", "Red keychain"
    )

    filtered = ReadFilter().filter(lost, [phone])

    check(
        "Different category excluded",
        len(filtered) == 0
    )

    # Test 3: Earlier found date excluded
    earlier = create(
        "Wallet", "Library", "Black",
        20261010, "black leather wallet",
        "Red keychain"
    )

    filtered = ReadFilter().filter(lost, [earlier])

    check(
        "Earlier date excluded",
        len(filtered) == 0
    )

    # Test 4: Score below 65 excluded
    low = create(
        "Wallet", "Gym", "Blue",
        20261030, "fabric pouch", "None"
    )

    scored = Scoring().Scorer([low], lost)

    check(
        "Below 65 excluded",
        len(Ranking.rankMatches(scored)) == 0
    )

    # Test 5: Exactly 65 included
    boundary = Records()
    boundary.totalScore = 65

    check(
        "Exactly 65 included",
        len(Ranking.rankMatches([boundary])) == 1
    )

    # Test 6: Empty array
    check(
        "Empty array returns no matches",
        len(Ranking.rankMatches([])) == 0
    )

    # Test 7: Two matches returned
    a = Records()
    a.totalScore = 90

    b = Records()
    b.totalScore = 80

    check(
        "Two matches returned",
        len(Ranking.rankMatches([a, b])) == 2
    )

    # Test 8: Third-place tie
    first = Records()
    first.totalScore = 95

    second = Records()
    second.totalScore = 85

    third = Records()
    third.totalScore = 70
    third.ufScore = 10

    fourth = Records()
    fourth.totalScore = 70
    fourth.ufScore = 20

    top3 = Ranking.rankMatches(
        [first, second, third, fourth]
    )

    check(
        "Third-place tie resolved",
        len(top3) == 3 and top3[2] is fourth
    )

    # Test 9: Missing description
    missing = create(
        "Wallet", "Library", "Black",
        20261012, "", "Red keychain"
    )

    missing.description = None

    scored = Scoring().Scorer([missing], lost)

    import math

    check(
        "Missing description handled",
        len(scored) == 1
        and math.isfinite(scored[0].totalScore)
    )

    # Test 10: Invalid date excluded
    invalid = create(
        "Wallet", "Library", "Black",
        20261340, "black wallet",
        "Red keychain"
    )

    filtered = ReadFilter().filter(lost, [invalid])

    check(
        "Invalid date excluded",
        len(filtered) == 0
    )

    print("\nPassed:", passed)
    print("Failed:", failed)


if __name__ == "__main__":
    main()