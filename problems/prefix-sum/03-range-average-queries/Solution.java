import java.util.*;

class Solution {
    public double[] rangeAverages(int[] nums, int[][] queries) {
        long[] prefix = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
        double[] answer = new double[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1];
            answer[j] = (double) (prefix[r + 1] - prefix[l]) / (r - l + 1);
        }
        return answer;
    }
}
