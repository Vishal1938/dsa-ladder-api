import java.util.*;

class Solution {
    public int maxMinGap(int[] positions, int balls) {
        int[] at = positions.clone();
        Arrays.sort(at);
        int best = 0;
        for (int gap = 0; gap <= at[at.length - 1] - at[0]; gap++) {   // try every gap
            int placed = 1;
            long last = at[0];
            for (int i = 1; i < at.length; i++)
                if (at[i] - last >= gap) {
                    placed++;
                    last = at[i];
                }
            if (placed >= balls) best = gap;
        }
        return best;
    }
}
