import java.util.*;

class Solution {
    public int[] maxPicks(int[] nums, long[] budgets) {
        Arrays.sort(nums);
        int[] out = new int[budgets.length];
        for (int q = 0; q < budgets.length; q++) {
            long spent = 0;
            for (int price : nums) {                             // add the items up again for every budget
                if (spent + price > budgets[q]) break;
                spent += price;
                out[q]++;
            }
        }
        return out;
    }
}
