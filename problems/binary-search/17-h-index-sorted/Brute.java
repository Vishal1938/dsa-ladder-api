import java.util.*;

class Solution {
    public int hIndex(int[] citations) {
        int n = citations.length;
        for (int h = n; h >= 1; h--) {                           // try every h, counting the papers each time
            int enough = 0;
            for (int c : citations) if (c >= h) enough++;
            if (enough >= h) return h;
        }
        return 0;
    }
}
