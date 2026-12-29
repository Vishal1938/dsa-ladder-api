import java.util.*;

class Solution {
    public long countDigitAnagramPairs(int[] nums) {
        String[] digits = new String[nums.length];
        for (int i = 0; i < nums.length; i++) {
            char[] cs = String.valueOf(nums[i]).toCharArray();
            Arrays.sort(cs);
            digits[i] = new String(cs);
        }
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (digits[i].equals(digits[j])) pairs++;
        return pairs;
    }
}
