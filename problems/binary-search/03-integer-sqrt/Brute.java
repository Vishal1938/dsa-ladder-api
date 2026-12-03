import java.util.*;

class Solution {
    public long floorSqrt(long x) {
        long m = 0;
        while (m + 1 <= x / (m + 1)) m++;           // step up one at a time
        return m;
    }
}
