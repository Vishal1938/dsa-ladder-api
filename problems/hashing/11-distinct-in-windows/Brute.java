import java.util.*;

class Solution {
    public int[] distinctInWindows(int[] nums, int k) {
        int[] answer = new int[nums.length - k + 1];
        for (int start = 0; start + k <= nums.length; start++) {
            Set<Integer> seen = new HashSet<>();             // built again from scratch for every window
            for (int i = start; i < start + k; i++) seen.add(nums[i]);
            answer[start] = seen.size();
        }
        return answer;
    }
}
