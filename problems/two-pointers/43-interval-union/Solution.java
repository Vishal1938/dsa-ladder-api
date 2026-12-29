import java.util.*;

class Solution {
    public int[][] intervalUnion(int[][] a, int[][] b) {
        List<int[]> out = new ArrayList<>();
        int i = 0, j = 0;
        while (i < a.length || j < b.length) {
            int[] next;                                           // whichever list starts earlier goes next
            if (j == b.length || (i < a.length && a[i][0] <= b[j][0])) next = a[i++];
            else next = b[j++];
            int[] last = out.isEmpty() ? null : out.get(out.size() - 1);
            // touching counts as joined, so the test is <= on the end, not <
            if (last != null && next[0] <= last[1]) last[1] = Math.max(last[1], next[1]);
            else out.add(new int[]{next[0], next[1]});
        }
        return out.toArray(new int[0][]);
    }
}
