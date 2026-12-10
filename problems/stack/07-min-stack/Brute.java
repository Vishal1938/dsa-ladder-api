import java.util.*;

class MinStack {
    private final List<Integer> values = new ArrayList<>();

    public MinStack() { }

    public void push(int x) { values.add(x); }

    public void pop() { values.remove(values.size() - 1); }

    public int top() { return values.get(values.size() - 1); }

    public int getMin() {                           // look through everything, every single time
        int best = values.get(0);
        for (int x : values) best = Math.min(best, x);
        return best;
    }
}
