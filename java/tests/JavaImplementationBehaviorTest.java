import java.util.Arrays;
import java.util.List;
import java.util.Map;

/** Independent behavior checks for the Java implementation examples. */
public class JavaImplementationBehaviorTest {
    private static int checks = 0;
    /** Assert a behavior contract and count the completed check. */
    private static void check(boolean condition, String message) {
        checks++;
        if (!condition) {
            throw new AssertionError(message);
        }
    }
    /** Verify that an operation rejects invalid input with a typed exception. */
    private static void expectInvalid(Runnable action, String message) {
        checks++;
        try {
            action.run();
        } catch (IllegalArgumentException expected) {
            return;
        }
        throw new AssertionError("Expected IllegalArgumentException: " + message);
    }
    public static void main(String[] args) {
        BankAccount a = new BankAccount(0);
        check(a.balance() == 0, "zero opening");
        a.deposit(10);
        a.withdraw(2.5);
        check(a.balance() == 7.5, "deposit/withdraw");
        expectInvalid(() -> new BankAccount(-1), "negative opening");
        expectInvalid(() -> a.deposit(0), "zero deposit");
        expectInvalid(() -> a.deposit(-1), "negative deposit");
        expectInvalid(() -> a.withdraw(0), "zero withdrawal");
        expectInvalid(() -> a.withdraw(100), "overdraft");
        check(a.balance() == 7.5, "failed operations preserve balance");

        check(new Rectangle(3, 4).area() == 12, "rectangle");
        check(new Rectangle(0, 4).area() == 0, "zero width");
        check(Math.abs(new Circle(2).area() - 4 * Math.PI) < 1e-9, "circle");
        List<Shape> shapes = Arrays.asList(new Rectangle(2, 5), new Circle(1));
        check(Math.abs(shapes.stream().mapToDouble(Shape::area).sum() - (10 + Math.PI)) < 1e-9,
              "polymorphic dispatch");

        Map<String, Integer> empty = WordCount.count(List.of());
        check(empty.isEmpty(), "empty words");
        Map<String, Integer> counts = WordCount.count(List.of("a", "b", "a", ""));
        check(counts.size() == 3 && counts.get("a") == 2 && counts.get("") == 1,
              "duplicates and empty token");

        GenericBox<Integer> numbers = new GenericBox<>(1);
        check(numbers.get() == 1, "generic get");
        numbers.set(-2);
        check(numbers.get() == -2, "generic set");
        GenericBox<String> strings = new GenericBox<>("first");
        strings.set("second");
        check(strings.get().equals("second"), "different generic type");

        check(StrictIntParser.parse("-42") == -42, "negative integer");
        check(StrictIntParser.parse("+7") == 7, "positive integer");
        expectInvalid(() -> StrictIntParser.parse("12x"), "trailing characters");
        expectInvalid(() -> StrictIntParser.parse(""), "empty string");
        expectInvalid(() -> StrictIntParser.parse("999999999999999999999"), "overflow");
        System.out.println(
            "Java implementation behavior PASS (" + checks + " checks across 5 implementation examples)"
        );
    }
}
