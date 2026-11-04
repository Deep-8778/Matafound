
public class TestReadFilter {

    public static void main(String[] args) {

        // Sample lost report
        Records lost = new Records();

        lost.category = "Wallet";
        lost.location = "Library";
        lost.color = "Black";
        lost.date = 20261012;
        lost.description = new String[]{
            "black", "leather", "wallet"
        };
        lost.UF = "Red keychain";

        ReadFilter reader = new ReadFilter();

        // Read found items from CSV
        Records[] foundItems =
            reader.fileReader("data/found_items.csv");

        System.out.println(
            "Total found records: " + foundItems.length
        );

        // Apply category and date filters
        Records[] matches =
            reader.filter(lost, foundItems);

        System.out.println(
            "Filtered matches: " + matches.length
        );

        for (Records item : matches) {
            System.out.println(
                item.category + " | "
                + item.location + " | "
                + item.color + " | "
                + item.date
            );
        }
    }
}
