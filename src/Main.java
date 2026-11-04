
import java.util.List;

public class Main {

    public static void main(String[] args) {

        System.out.println("=== MataFound Version 0 ===");

        // Step 1: Read lost and found reports from CSV files
        ReadFilter reader = new ReadFilter();

        Records[] lostItems =
            reader.fileReader("data/lost_reports.csv");

        Records[] foundItems =
            reader.fileReader("data/found_items.csv");

        System.out.println("Lost reports loaded: "
            + lostItems.length);

        System.out.println("Found records loaded: "
            + foundItems.length);

        // Check if records are available
        if (lostItems.length == 0) {
            System.out.println("No lost reports available.");
            return;
        }

        if (foundItems.length == 0) {
            System.out.println("No found items available.");
            return;
        }

        // Step 2: Initialize scoring
        Scoring scoring = new Scoring();

        // Step 3: Process each lost report
        for (int i = 0; i < lostItems.length; i++) {

            Records lost = lostItems[i];

            System.out.println("\n============================");
            System.out.println("Lost Report #" + (i + 1));
            System.out.println("============================");

            System.out.println("Category: " + lost.category);
            System.out.println("Location: " + lost.location);
            System.out.println("Color: " + lost.color);
            System.out.println("Date: " + lost.date);

            System.out.println("Description: "
                + String.join(" ", lost.description));

            System.out.println("Unique Features: " + lost.UF);

            // Step 4: Filter by category and date
            Records[] filtered =
                reader.filter(lost, foundItems);

            System.out.println("\nEligible candidates: "
                + filtered.length);

            // Step 5: Calculate similarity scores
            Records[] scored =
                scoring.Scorer(filtered, lost);

            // Step 6: Rank and select top 3 matches
            List<Records> top3 =
                Ranking.rankMatches(scored);

            // Step 7: Display matching results
            if (top3.isEmpty()) {

                System.out.println("No matches found.");

            } else {

                System.out.println("\nTop Matching Items:");

                for (int j = 0; j < top3.size(); j++) {

                    Records item = top3.get(j);

                    System.out.println("\nMatch #" + (j + 1));

                    System.out.println("Category: "
                        + item.category);

                    System.out.println("Location: "
                        + item.location);

                    System.out.println("Color: "
                        + item.color);

                    System.out.println("Date: "
                        + item.date);

                    System.out.println("Description: "
                        + String.join(" ", item.description));

                    System.out.println("Unique Features: "
                        + item.UF);

                    System.out.printf(
                        "Match Score: %.2f%%%n",
                        item.totalScore
                    );
                }
            }
        }

        System.out.println("\n=== Matching Complete ===");
    }
}
