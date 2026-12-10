import java.util.*;

class Solution {
    public long bracketScore(String s) {
        return score(s, 0, s.length() - 1);
    }

    /** Score of the balanced stretch s[from..to], split into its top-level groups. */
    private long score(String s, int from, int to) {
        long total = 0;
        int at = from;
        while (at <= to) {
            int depth = 0, end = at;
            for (int i = at; i <= to; i++) {        // find where this top-level group closes
                depth += s.charAt(i) == '(' ? 1 : -1;
                if (depth == 0) { end = i; break; }
            }
            total += end == at + 1 ? 1 : 2 * score(s, at + 1, end - 1);
            at = end + 1;
        }
        return total;
    }
}
