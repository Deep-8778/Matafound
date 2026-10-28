
import java.util.List;

public class Main {

    public static void main(String[] args) {

        System.out.println("=== MataFound Version 0 ===");

        // Create sample lost report
        Records lost = new Records();

        lost.category = "Wallet";
        lost.location = "Library";
        lost.color = "Black";
        lost.date = 20261012;
        lost.description = new String[]{
            "black", "leather", "wallet"
        };
        lost.UF = "Red keychain";

        // Step 1: Read found items
        ReadFilter reader = new ReadFilter();

        Records[] foundItems =
            reader.fileReader("found_items.csv");

        System.out.println(
            "Found records loaded: " + foundItems.length
        );

        // Step 2: Filter by category and date
        Records[] filtered =
            reader.filter(lost, foundItems);

        System.out.println(
            "Eligible candidates: " + filtered.length
        );

        // Step 3: Calculate similarity scores
        Scoring scoring = new Scoring();

        Records[] scored =
            scoring.Scorer(filtered, lost);

        // Step 4: Rank and select top 3
        List<Records> top3 =
            Ranking.rankMatches(scored);

        // Step 5: Display results
        if (top3.isEmpty()) {

            System.out.println("No matches found.");

        } else {

            System.out.println("\nTop Matching Items:");

   
for (int i = 0; i < top3.size(); i++) {

    Records item = top3.get(i);

    System.out.println("\nMatch #" + (i + 1));
    System.out.println("Category: " + item.category);
    System.out.println("Location: " + item.location);
    System.out.println("Color: " + item.color);
    System.out.println("Date: " + item.date);

    System.out.println("Description: " +
        String.join(" ", item.description));

    System.out.println("Unique Features: " + item.UF);

    System.out.printf(
        "Match Score: %.2f%%%n",
        item.totalScore
    );
}

        }
    }
}
