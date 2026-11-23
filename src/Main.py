if __package__:
    from .ReadFilter import ReadFilter
    from .Scoring import Scoring
    from .Ranking import Ranking
else:
    from ReadFilter import ReadFilter
    from Scoring import Scoring
    from Ranking import Ranking


def main():

    print("=== MataFound Version 0 ===")

    # Step 1: Read lost and found reports from CSV files
    reader = ReadFilter()

    lostItems = reader.fileReader("data/generated_lost_reports.csv")
    foundItems = reader.fileReader("data/generated_found_reports.csv")

    print("Lost reports loaded:", len(lostItems))
    print("Found records loaded:", len(foundItems))

    # Check if records are available
    if len(lostItems) == 0:
        print("No lost reports available.")
        return

    if len(foundItems) == 0:
        print("No found items available.")
        return

    # Step 2: Initialize scoring
    scoring = Scoring()

    # Step 3: Process each lost report
    for i, lost in enumerate(lostItems):

        print("\n============================")
        print("Lost Report #" + str(i + 1))
        print("============================")

        print("Category:", lost.category)
        print("Location:", lost.location)
        print("Color:", lost.color)
        print("Date:", lost.date)
        print("Description:", lost.description)
        print("Unique Features:", lost.UF)

        # Step 4: Filter by category and date
        filtered = reader.filter(lost, foundItems)

        print("\nEligible candidates:", len(filtered))

        # Step 5: Calculate similarity scores
        scored = scoring.Scorer(filtered, lost)

        # Step 6: Rank and select top 3 matches
        top3 = Ranking.rankMatches(scored)

        # Step 7: Display matching results
        if len(top3) == 0:

            print("No matches found.")

        else:

            print("\nTop Matching Items:")

            for j, item in enumerate(top3):

                print("\nMatch #" + str(j + 1))
                print("Category:", item.category)
                print("Location:", item.location)
                print("Color:", item.color)
                print("Date:", item.date)

                print("Description:",  item.description)

                print("Unique Features:", item.UF)

                print(f"Match Score: {item.totalScore:.2f}%")
                print(f"Description Score: {item.descriptionScore:.2f}")

    print("\n=== Matching Complete ===")


if __name__ == "__main__":
    main()