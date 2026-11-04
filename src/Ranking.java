
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class Ranking {

    public static List<Records> rankMatches(Records[] matches) {

        List<Records> qualified = new ArrayList<>();

        // Keep only scores of 65 or higher
        for (Records item : matches) {
            if (item != null && item.totalScore >= 65) {
                qualified.add(item);
            }
        }

        // Sort highest score first and resolve ties
        qualified.sort(
            Comparator
                .comparingDouble((Records r) -> r.totalScore)
                .thenComparingDouble(r -> r.ufScore)
                .thenComparingDouble(r -> r.locationScore)
                .thenComparingDouble(r -> r.dateScore)
                .thenComparingDouble(r -> r.descriptionScore)
                .thenComparingDouble(r -> r.colorScore)
                .reversed()
        );

        // Return up to three matches
        return new ArrayList<>(
            qualified.subList(
                0, Math.min(3, qualified.size())
            )
        );
    }
}
