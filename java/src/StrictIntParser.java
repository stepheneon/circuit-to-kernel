/** Parses a signed base-10 integer, rejecting invalid syntax and overflow. */
public class StrictIntParser {
    static int parse(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException error) {
            throw new IllegalArgumentException("not an integer: " + text, error);
        }
    }

    public static void main(String[] args) {
        if (parse("42") != 42) {
            throw new AssertionError("positive integer parsing failed");
        }

        boolean rejected = false;
        try {
            parse("x");
        } catch (IllegalArgumentException expected) {
            rejected = true;
        }
        if (!rejected) {
            throw new AssertionError("invalid text was accepted");
        }
        System.out.println("StrictIntParser PASS");
    }
}
