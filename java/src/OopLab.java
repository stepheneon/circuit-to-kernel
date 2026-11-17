import java.util.ArrayList;
import java.util.List;

/** Contract implemented by objects that expose a short status description. */
interface Describable {
    String describe();
}

abstract class WorkItem implements Describable {
    protected final String title;

    WorkItem(String title) {
        this.title = title;
    }
}

final class TaskItem extends WorkItem {
    private boolean completed;

    TaskItem(String title) {
        super(title);
    }

    void complete() {
        completed = true;
    }

    @Override
    public String describe() {
        return title + ":" + (completed ? "done" : "todo");
    }
}

/** Uses interface dispatch, inheritance, collections and a generic helper. */
public class OopLab {
    static <T> T first(List<T> values) {
        if (values.isEmpty()) {
            throw new IllegalArgumentException("empty list");
        }
        return values.get(0);
    }

    public static void main(String[] args) {
        List<TaskItem> tasks = new ArrayList<>();
        tasks.add(new TaskItem("compile modules"));
        tasks.add(new TaskItem("run integration tests"));
        tasks.get(0).complete();

        for (TaskItem task : tasks) {
            System.out.println(task.describe());
        }
        System.out.println("first=" + first(tasks).describe());
    }
}
