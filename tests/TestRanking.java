
import java.util.List;

public class TestRanking {

    public static void main(String[] args) {

        Records a = new Records();
        a.category = "Wallet";
        a.totalScore = 92;

        Records b = new Records();
        b.category = "Wallet";
        b.totalScore = 78;

        Records c = new Records();
        c.category = "Wallet";
        c.totalScore = 67;
        c.ufScore = 15;

        Records d = new Records();
        d.category = "Wallet";
        d.totalScore = 67;
        d.ufScore = 20;

        Records e = new Records();
        e.category = "Wallet";
        e.totalScore = 42;

        Records[] matches = {a, b, c, d, e};

        List<Records> top3 = Ranking.rankMatches(matches);

        System.out.println("MataFound Ranking Results:");

        for (int i = 0; i < top3.size(); i++) {
            System.out.println(
                "Rank " + (i + 1)
                + ": Score = " + top3.get(i).totalScore
                + ", UF = " + top3.get(i).ufScore
            );
        }
    }
}
