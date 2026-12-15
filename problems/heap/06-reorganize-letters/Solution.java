import java.util.*;

class Solution {
    public String reorganize(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        // most copies first, and on a tie the earlier letter
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> p[1] != q[1] ? q[1] - p[1] : p[0] - q[0]);
        for (int letter = 0; letter < 26; letter++) if (count[letter] > 0) heap.add(new int[]{letter, count[letter]});
        StringBuilder out = new StringBuilder(s.length());
        int[] justPlaced = null;                                 // held back for exactly one turn
        while (!heap.isEmpty()) {
            int[] best = heap.poll();
            out.append((char) ('a' + best[0]));
            best[1]--;
            if (justPlaced != null) heap.add(justPlaced);
            justPlaced = best[1] > 0 ? best : null;
        }
        return justPlaced == null ? out.toString() : "";         // a letter left over cannot be placed anywhere
    }
}
