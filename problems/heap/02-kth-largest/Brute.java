import java.util.*;

class Solution {
    public int kthLargest(int[] nums, int k) {
        int[] sorted = nums.clone();                             // sort the lot and count in from the top
        Arrays.sort(sorted);
        return sorted[sorted.length - k];
    }
}
