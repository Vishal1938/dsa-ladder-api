import java.util.*;

class Solution {
    public long countWithAllThree(String s) {
        int[] lastAt = {-1, -1, -1};
        long count = 0;
        for (int r = 0; r < s.length(); r++) {
            lastAt[s.charAt(r) - 'a'] = r;
            // the start may be anywhere up to the earliest of the three latest sightings
            count += Math.min(lastAt[0], Math.min(lastAt[1], lastAt[2])) + 1;
        }
        return count;
    }
}
