import java.util.*;

class Solution {
    public int[] rangeProductSign(int[] nums, int[][] queries) {
        int n = nums.length;
        int[] zeros = new int[n + 1], negatives = new int[n + 1];
        for (int i = 0; i < n; i++) {
            zeros[i + 1] = zeros[i] + (nums[i] == 0 ? 1 : 0);
            negatives[i + 1] = negatives[i] + (nums[i] < 0 ? 1 : 0);
        }
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1];
            if (zeros[r + 1] - zeros[l] > 0) answer[j] = 0;   // one zero decides the whole product
            else answer[j] = (negatives[r + 1] - negatives[l]) % 2 == 0 ? 1 : -1;
        }
        return answer;
    }
}
