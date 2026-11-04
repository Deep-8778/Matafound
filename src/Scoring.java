
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.HashSet;
import java.util.Set;

public class Scoring {

    // Accept array of filtered items and item being compared to
    public Records[] Scorer(Records[] matches, Records to_be_compared) {

        // Assign each item their similarity scores
        for (Records item : matches) {

            if (item == null) {
                continue;
            }

            item.locationScore =
                30 * loc_compare(to_be_compared, item);

            item.colorScore =
                10 * color_compare(to_be_compared, item);

            item.dateScore =
                25 * date_compare(to_be_compared, item);

            item.descriptionScore =
                15 * description_compare(to_be_compared, item);

            item.ufScore =
                20 * UF_compare(to_be_compared, item);

            // Calculate total similarity score
            item.totalScore =
                item.locationScore +
                item.colorScore +
                item.dateScore +
                item.descriptionScore +
                item.ufScore;
        }

        // Pass on array with calculated scores
        // Ranking.java filters scores below threshold 65
        return matches;
    }

    // Returns points between 0 and 1 based on the distance
    // of the locations of first and second.
    // Version 0: exact location comparison
    private double loc_compare(Records first, Records second) {

        if (first.location == null ||
            second.location == null) {
            return 0.0;
        }

        String location1 = first.location.trim();
        String location2 = second.location.trim();

        if (location1.isEmpty() || location2.isEmpty()) {
            return 0.0;
        }

        if (location1.equalsIgnoreCase(location2)) {
            return 1.0;
        }

        return 0.0;
    }

    // Returns points between 0 and 1 based on how similar
    // the color fields of first and second are.
    // Version 0: exact color comparison
    private double color_compare(Records first, Records second) {

        if (first.color == null ||
            second.color == null) {
            return 0.0;
        }

        String color1 = first.color.trim();
        String color2 = second.color.trim();

        if (color1.isEmpty() || color2.isEmpty()) {
            return 0.0;
        }

        if (color1.equalsIgnoreCase(color2)) {
            return 1.0;
        }

        return 0.0;
    }

    // Returns points between 0 and 1 based on the distance
    // between the dates of first and second.
    // Each day later decreases similarity by 0.05
    private double date_compare(Records first, Records second) {

        try {

            LocalDate lostDate = parseDate(first.date);
            LocalDate foundDate = parseDate(second.date);

            long daysLater = ChronoUnit.DAYS.between(
                lostDate, foundDate
            );

            // Found date cannot be before lost date
            if (daysLater < 0) {
                return 0.0;
            }

            // Normalize date similarity between 0 and 1
            return Math.max(
                0.0,
                1.0 - (0.05 * daysLater)
            );

        } catch (RuntimeException e) {
            return 0.0;
        }
    }

    // Converts integer date YYYYMMDD into LocalDate
    private LocalDate parseDate(int date) {

        int year = date / 10000;
        int month = (date / 100) % 100;
        int day = date % 100;

        return LocalDate.of(year, month, day);
    }

    // Returns points between 0 and 1 based on the
    // similarity of the descriptions of first and second.
    // Version 0: compare unique words
    private double description_compare(
            Records first, Records second) {

        if (first.description == null ||
            second.description == null) {
            return 0.0;
        }

        // Store unique words from both descriptions
        Set<String> firstWords = new HashSet<>();
        Set<String> secondWords = new HashSet<>();

        // Read first description
        for (String word : first.description) {

            if (word != null && !word.trim().isEmpty()) {
                firstWords.add(
                    word.trim().toLowerCase()
                );
            }
        }

        // Read second description
        for (String word : second.description) {

            if (word != null && !word.trim().isEmpty()) {
                secondWords.add(
                    word.trim().toLowerCase()
                );
            }
        }

        if (firstWords.isEmpty()) {
            return 0.0;
        }

        // Count matching words
        int matchingWords = 0;

        for (String word : firstWords) {

            if (secondWords.contains(word)) {
                matchingWords++;
            }
        }

        // Return similarity between 0 and 1
        return (double) matchingWords / firstWords.size();
    }

    // Returns points between 0 and 1 based on similarity
    // of unique features (UF) of first and second.
    // Version 0: exact text comparison
    private double UF_compare(Records first, Records second) {

        if (first.UF == null || second.UF == null) {
            return 0.0;
        }

        String firstUF = first.UF.trim();
        String secondUF = second.UF.trim();

        if (firstUF.isEmpty() || secondUF.isEmpty()) {
            return 0.0;
        }

        // If both unique features are equal
        if (firstUF.equalsIgnoreCase(secondUF)) {
            return 1.0;
        }

        // Otherwise return 0
        return 0.0;
    }
}
