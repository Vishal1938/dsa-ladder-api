import java.util.*;

class Solution {
    public int maxMinGap(int[] positions, int balls) {
        int[] at = positions.clone();
        Arrays.sort(at);
        int lo = 0, hi = at[at.length - 1] - at[0];
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;       // round up, we want the largest that works
            if (fits(at, mid, balls)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean fits(int[] at, int gap, int balls) {
        int placed = 1;
        long last = at[0];
        for (int i = 1; i < at.length; i++)
            if (at[i] - last >= gap) {
                placed++;
                last = at[i];
            }
        return placed >= balls;
    }
}
