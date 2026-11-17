/** Stores a mutable value while retaining the compile-time generic type. */
public class GenericBox<T> {
    private T value;

    public GenericBox(T value) {
        this.value = value;
    }

    public T get() {
        return value;
    }

    public void set(T value) {
        this.value = value;
    }

    public static void main(String[] args) {
        GenericBox<Integer> box = new GenericBox<>(3);
        box.set(5);
        if (box.get() != 5) {
            throw new AssertionError("box value changed unexpectedly");
        }
        System.out.println("GenericBox PASS");
    }
}
