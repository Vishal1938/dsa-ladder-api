import java.util.*;

class Solution {
    public int[] rangeProductSign(int[] nums, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {            // walk the range again, tracking only the sign
            int sign = 1;
            for (int i = queries[j][0]; i <= queries[j][1]; i++) {
                if (nums[i] == 0) {
                    sign = 0;
                    break;
                }
                if (nums[i] < 0) sign = -sign;
            }
            answer[j] = sign;
        }
        return answer;
    }
}
