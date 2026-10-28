
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.time.DateTimeException;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

public class ReadFilter {

    // Read found records from a CSV file
    public Records[] fileReader(String path) {

        List<Records> foundItems = new ArrayList<>();

        try (BufferedReader reader =
                new BufferedReader(new FileReader(path))) {

            String line;
            boolean firstLine = true;

            while ((line = reader.readLine()) != null) {
                if (line.trim().toLowerCase().startsWith("category,")) {
    continue;
}

                // Skip CSV header
                if (firstLine) {
                    firstLine = false;
                    continue;
                }

                if (line.trim().isEmpty()) {
                    continue;
                }

                // Split CSV columns
                String[] fields = line.split(",", -1);

                if (fields.length != 6) {
                    System.out.println(
                        "Skipping invalid record: " + line
                    );
                    continue;
                }

                try {
                    Records item = new Records();

                    item.category = fields[0].trim();
                    item.location = fields[1].trim();
                    item.color = fields[2].trim();
                    item.date = Integer.parseInt(
                        fields[3].trim()
                    );

                    // Validate the date
                    parseDate(item.date);

                    // Description words separated by spaces
                    item.description =
                        fields[4].trim().split("\\s+");

                    item.UF = fields[5].trim();

                    foundItems.add(item);

                } catch (IllegalArgumentException e) {
                    System.out.println(
                        "Skipping record with invalid data: "
                        + line
                    );
                }
            }

        } catch (IOException e) {
            System.out.println(
                "Error reading file: " + e.getMessage()
            );
        }

        return foundItems.toArray(new Records[0]);
    }

    // Filter records based on lost category and date
    public Records[] filter(
            Records lost,
            Records[] foundItems) {

        List<Records> matches = new ArrayList<>();

        LocalDate lostDate;

        try {
            lostDate = parseDate(lost.date);
        } catch (DateTimeException e) {
            System.out.println("Invalid lost-item date.");
            return new Records[0];
        }

        for (Records found : foundItems) {

            if (found == null ||
                found.category == null ||
                lost.category == null) {
                continue;
            }

            // Same category
            boolean sameCategory =
                found.category.trim().equalsIgnoreCase(
                    lost.category.trim()
                );

            // Found date >= lost date
            boolean validDate = false;

            try {
                LocalDate foundDate =
                    parseDate(found.date);

                validDate =
                    !foundDate.isBefore(lostDate);

            } catch (DateTimeException e) {
                continue;
            }

            if (sameCategory && validDate) {
                matches.add(found);
            }
        }

        return matches.toArray(new Records[0]);
    }

    // Convert YYYYMMDD integer into LocalDate
    private LocalDate parseDate(int date) {

        int year = date / 10000;
        int month = (date / 100) % 100;
        int day = date % 100;

        return LocalDate.of(year, month, day);
    }
}
