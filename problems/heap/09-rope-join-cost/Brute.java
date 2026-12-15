import java.util.*;

class Solution {
    public long minJoinCost(int[] ropes) {
        List<Long> pieces = new ArrayList<>();
        for (int length : ropes) pieces.add((long) length);
        long total = 0;
        while (pieces.size() > 1) {
            int first = 0;                                       // hunt for the two shortest by hand each time
            for (int i = 1; i < pieces.size(); i++) if (pieces.get(i) < pieces.get(first)) first = i;
            long shortest = pieces.remove(first);
            int second = 0;
            for (int i = 1; i < pieces.size(); i++) if (pieces.get(i) < pieces.get(second)) second = i;
            long joined = shortest + pieces.remove(second);
            total += joined;
            pieces.add(joined);
        }
        return total;
    }
}
