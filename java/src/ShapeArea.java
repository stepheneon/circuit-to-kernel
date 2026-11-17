import java.util.List;

/** Interface shared by area-computable shapes. */
interface Shape {
    double area();
}

final class Rectangle implements Shape {
    private final double width;
    private final double height;

    Rectangle(double width, double height) {
        if (!Double.isFinite(width) || !Double.isFinite(height)
                || width < 0 || height < 0) {
            throw new IllegalArgumentException("invalid rectangle dimensions");
        }
        this.width = width;
        this.height = height;
    }

    @Override
    public double area() {
        return width * height;
    }
}

final class Circle implements Shape {
    private final double radius;

    Circle(double radius) {
        if (!Double.isFinite(radius) || radius < 0) {
            throw new IllegalArgumentException("invalid circle radius");
        }
        this.radius = radius;
    }

    @Override
    public double area() {
        return Math.PI * radius * radius;
    }
}

/** Evaluates interface dispatch across multiple shape implementations. */
public class ShapeArea {
    public static void main(String[] args) {
        List<Shape> shapes = List.of(new Rectangle(3, 4), new Circle(1));
        double total = shapes.stream().mapToDouble(Shape::area).sum();
        if (Math.abs(total - (12 + Math.PI)) > 1e-9) {
            throw new AssertionError("shape areas do not add up");
        }
        System.out.println("ShapeArea PASS");
    }
}
