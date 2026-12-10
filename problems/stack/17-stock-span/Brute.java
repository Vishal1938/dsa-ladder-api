import java.util.*;

class StockSpanner {
    private final List<Integer> prices = new ArrayList<>();

    public StockSpanner() { }

    public int next(int today) {
        prices.add(today);
        int covered = 0;
        for (int i = prices.size() - 1; i >= 0; i--) {   // walk all the way back, every single call
            if (prices.get(i) > today) break;
            covered++;
        }
        return covered;
    }
}
