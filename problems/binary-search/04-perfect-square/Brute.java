import java.util.*;

class Solution {
    public boolean isPerfectSquare(long x) {
        for (long m = 0; m == 0 || m <= x / m; m++)   // step up until m * m would pass x
            if (m * m == x) return true;
        return false;
    }
}
