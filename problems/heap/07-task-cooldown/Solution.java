import java.util.*;

class Solution {
    public int leastIntervals(char[] tasks, int n) {
        int[] count = new int[26];
        for (char task : tasks) count[task - 'A']++;
        int most = 0, tied = 0;
        for (int kind = 0; kind < 26; kind++) most = Math.max(most, count[kind]);
        for (int kind = 0; kind < 26; kind++) if (count[kind] == most) tied++;
        // the frame of the commonest job, or just the jobs themselves when the gaps are already full
        return Math.max(tasks.length, (most - 1) * (n + 1) + tied);
    }
}
