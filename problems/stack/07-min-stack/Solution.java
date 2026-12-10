import java.util.*;

class MinStack {
    private int[] value = new int[16];
    private int[] smallest = new int[16];           // smallest value at or below this level
    private int size = 0;

    public MinStack() { }

    public void push(int x) {
        if (size == value.length) {
            value = Arrays.copyOf(value, size * 2);
            smallest = Arrays.copyOf(smallest, size * 2);
        }
        value[size] = x;
        smallest[size] = size == 0 ? x : Math.min(x, smallest[size - 1]);
        size++;
    }

    public void pop() { size--; }

    public int top() { return value[size - 1]; }

    public int getMin() { return smallest[size - 1]; }
}
