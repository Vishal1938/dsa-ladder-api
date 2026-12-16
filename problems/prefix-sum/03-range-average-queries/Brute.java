import java.util.*;

class Solution {
    public double[] rangeAverages(int[] nums, int[][] queries) {
        double[] answer = new double[queries.length];
        for (int j = 0; j < queries.length; j++) {
            long sum = 0;                                    // add the range up again for every question
            for (int i = queries[j][0]; i <= queries[j][1]; i++) sum += nums[i];
            answer[j] = (double) sum / (queries[j][1] - queries[j][0] + 1);
        }
        return answer;
    }
}
