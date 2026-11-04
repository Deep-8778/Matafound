
import java.util.List;

public class TestMataFound {

    private static int passed = 0;
    private static int failed = 0;

    public static void main(String[] args) {

        System.out.println("=== MataFound V0 Tests ===");

        // Test 1: Perfect match
        Records lost = create("Wallet", "Library",
                "Black", 20261012,
                "black leather wallet", "Red keychain");

        Records perfect = create("Wallet", "Library",
                "Black", 20261012,
                "black leather wallet", "Red keychain");

        Records[] scored = new Scoring().Scorer(
                new Records[]{perfect}, lost);

        check("Perfect match = 100",
                Math.abs(scored[0].totalScore - 100) < 0.001);

        // Test 2: Different category excluded
        Records phone = create("Phone", "Library",
                "Black", 20261012,
                "black phone", "Red keychain");

        Records[] filtered = new ReadFilter().filter(
                lost, new Records[]{phone});

        check("Different category excluded",
                filtered.length == 0);

        // Test 3: Earlier found date excluded
        Records earlier = create("Wallet", "Library",
                "Black", 20261010,
                "black leather wallet", "Red keychain");

        filtered = new ReadFilter().filter(
                lost, new Records[]{earlier});

        check("Earlier date excluded",
                filtered.length == 0);

        // Test 4: Score below threshold excluded
        Records low = create("Wallet", "Gym",
                "Blue", 20261030,
                "fabric pouch", "None");

        scored = new Scoring().Scorer(
                new Records[]{low}, lost);

        check("Below 65 excluded",
                Ranking.rankMatches(scored).isEmpty());

        // Test 5: Exactly 65 is included
        Records boundary = new Records();
        boundary.totalScore = 65;

        check("Exactly 65 included",
                Ranking.rankMatches(
                    new Records[]{boundary}).size() == 1);

        // Test 6: Empty candidates
        check("Empty array returns no matches",
                Ranking.rankMatches(
                    new Records[0]).isEmpty());

        // Test 7: Only two matches
        Records a = new Records();
        a.totalScore = 90;

        Records b = new Records();
        b.totalScore = 80;

        check("Two matches returned",
                Ranking.rankMatches(
                    new Records[]{a, b}).size() == 2);

        // Test 8: Third-place tie
        Records first = new Records();
        first.totalScore = 95;

        Records second = new Records();
        second.totalScore = 85;

        Records third = new Records();
        third.totalScore = 70;
        third.ufScore = 10;

        Records fourth = new Records();
        fourth.totalScore = 70;
        fourth.ufScore = 20;

        List<Records> top3 = Ranking.rankMatches(
                new Records[]{first, second, third, fourth});

        check("Third-place tie resolved",
                top3.size() == 3 && top3.get(2) == fourth);

        // Test 9: Missing description
        Records missing = create("Wallet", "Library",
                "Black", 20261012, "", "Red keychain");
        missing.description = null;

        scored = new Scoring().Scorer(
                new Records[]{missing}, lost);

        check("Missing description handled",
                scored.length == 1 &&
                Double.isFinite(scored[0].totalScore));

        // Test 10: Invalid found date
        Records invalid = create("Wallet", "Library",
                "Black", 20261340,
                "black wallet", "Red keychain");

        filtered = new ReadFilter().filter(
                lost, new Records[]{invalid});

        check("Invalid date excluded",
                filtered.length == 0);

        System.out.println("\nPassed: " + passed);
        System.out.println("Failed: " + failed);
    }

    private static Records create(
            String category, String location,
            String color, int date,
            String description, String uf) {

        Records r = new Records();
        r.category = category;
        r.location = location;
        r.color = color;
        r.date = date;
        r.description = description.isEmpty()
                ? new String[0]
                : description.split("\\s+");
        r.UF = uf;
        return r;
    }

    private static void check(String name, boolean result) {
        if (result) {
            passed++;
            System.out.println("PASS: " + name);
        } else {
            failed++;
            System.out.println("FAIL: " + name);
        }
    }
}
