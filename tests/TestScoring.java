
public class TestScoring {

    public static void main(String[] args) {

        // Create lost item
        Records lost = new Records();
        lost.category = "Wallet";
        lost.location = "Library";
        lost.color = "Black";
        lost.date = 20261012;
        lost.description = new String[]{
            "black", "leather", "wallet"
        };
        lost.UF = "Red keychain";

        // Perfect match
        Records found1 = new Records();
        found1.category = "Wallet";
        found1.location = "Library";
        found1.color = "Black";
        found1.date = 20261012;
        found1.description = new String[]{
            "black", "leather", "wallet"
        };
        found1.UF = "Red keychain";

        // Partial match
        Records found2 = new Records();
        found2.category = "Wallet";
        found2.location = "Library";
        found2.color = "Brown";
        found2.date = 20261014;
        found2.description = new String[]{
            "leather", "wallet"
        };
        found2.UF = "Zipper";

        Records[] matches = {found1, found2};

        Scoring scoring = new Scoring();
        Records[] results = scoring.Scorer(matches, lost);

        for (int i = 0; i < results.length; i++) {

            Records item = results[i];

            System.out.println(
                "\nFound Item " + (i + 1)
            );

            System.out.println(
                "Location: " + item.locationScore
            );

            System.out.println(
                "Color: " + item.colorScore
            );

            System.out.println(
                "Date: " + item.dateScore
            );

            System.out.println(
                "Description: " + item.descriptionScore
            );

            System.out.println(
                "Unique Features: " + item.ufScore
            );

            System.out.printf(
                "TOTAL: %.2f%%\n", item.totalScore
            );
        }
    }
}
