import java.util.*;

class Solution {
    public int peakIndex(int[] mountain) {
        int best = 0;
        for (int i = 0; i < mountain.length; i++) if (mountain[i] > mountain[best]) best = i;
        return best;
    }
}
