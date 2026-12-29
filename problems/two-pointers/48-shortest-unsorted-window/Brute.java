import java.util.*;

class Solution {
    public int shortestUnsorted(int[] nums) {
        int[] tidy = nums.clone();                                // sort a copy and see where they differ
        Arrays.sort(tidy);
        int start = 0, end = nums.length - 1;
        while (start < nums.length && nums[start] == tidy[start]) start++;
        while (end > start && nums[end] == tidy[end]) end--;
        return start >= nums.length ? 0 : end - start + 1;
    }
}
