import java.util.*;

class Solution {
    public int minMerges(int[] nums) {
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        // blocks[i][j] = the most blocks nums[i..j] can be cut into so the block totals read as a palindrome
        int[][] blocks = new int[n][n];
        for (int len = 1; len <= n; len++)
            for (int i = 0; i + len - 1 < n; i++) {
                int j = i + len - 1;
                if (i == j) {
                    blocks[i][j] = 1;
                    continue;
                }
                int best = 1;                                    // fusing the whole stretch always works
                for (int a = i; a < j; a++) {
                    long head = prefix[a + 1] - prefix[i];
                    for (int b = j; b > a; b--) {
                        long tail = prefix[j + 1] - prefix[b];
                        if (tail > head) break;
                        if (tail == head)
                            best = Math.max(best, 2 + (a + 1 <= b - 1 ? blocks[a + 1][b - 1] : 0));
                    }
                }
                blocks[i][j] = best;
            }
        return n - blocks[0][n - 1];
    }
}
