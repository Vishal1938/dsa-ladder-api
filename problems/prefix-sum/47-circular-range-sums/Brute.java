import java.util.*;

class Solution {
    public long[] circularRangeSums(int[] nums, int[][] queries) {
        int n = nums.length;
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk the ring again for every question
            int l = queries[j][0], r = queries[j][1];
            int steps = (r - l + n) % n + 1;
            long sum = 0;
            for (int step = 0; step < steps; step++) sum += nums[(l + step) % n];
            answer[j] = sum;
        }
        return answer;
    }
}
