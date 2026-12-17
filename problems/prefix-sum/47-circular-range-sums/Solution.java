import java.util.*;

class Solution {
    public long[] circularRangeSums(int[] nums, int[][] queries) {
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1];
            if (l <= r) answer[j] = prefix[r + 1] - prefix[l];
            else answer[j] = prefix[n] - prefix[l] + prefix[r + 1];   // the tail, then the head
        }
        return answer;
    }
}
