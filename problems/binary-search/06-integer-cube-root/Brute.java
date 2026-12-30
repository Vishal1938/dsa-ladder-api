import java.util.*;

class Solution {
    public long floorCbrt(long x) {
        long m = 0;
        while ((m + 1) * (m + 1) * (m + 1) <= x) m++;           // count upwards one edge at a time
        return m;
    }
}
