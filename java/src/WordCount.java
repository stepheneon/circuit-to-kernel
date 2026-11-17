import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** Counts string tokens in expected O(n) hash-map operations. */
public class WordCount {
    static Map<String, Integer> count(List<String> words) {
        Map<String, Integer> counts = new HashMap<>();
        for (String word : words) {
            counts.merge(word, 1, Integer::sum);
        }
        return counts;
    }

    public static void main(String[] args) {
        Map<String, Integer> counts = count(List.of("a", "b", "a"));
        if (counts.get("a") != 2) {
            throw new AssertionError("token counts differ");
        }
        System.out.println("WordCount PASS");
    }
}
