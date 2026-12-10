import java.util.*;

class StockSpanner {
    private int[] price = new int[16];
    private int[] span = new int[16];
    private int size = 0;

    public StockSpanner() { }

    public int next(int today) {
        int covered = 1;
        while (size > 0 && price[size - 1] <= today) covered += span[--size];   // absorb what that day covered
        if (size == price.length) {
            price = Arrays.copyOf(price, size * 2);
            span = Arrays.copyOf(span, size * 2);
        }
        price[size] = today;
        span[size++] = covered;
        return covered;
    }
}
