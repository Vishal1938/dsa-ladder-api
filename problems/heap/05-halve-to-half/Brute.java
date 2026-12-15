import java.util.*;

class Solution {
    public int minHalvings(int[] nums) {
        double[] loads = new double[nums.length];
        double total = 0;
        for (int i = 0; i < nums.length; i++) {
            loads[i] = nums[i];
            total += nums[i];
        }
        double target = total / 2;
        int moves = 0;
        while (total > target) {
            int biggest = 0;                                     // look through every job, every single move
            for (int i = 1; i < loads.length; i++) if (loads[i] > loads[biggest]) biggest = i;
            double half = loads[biggest] / 2;
            loads[biggest] = half;
            total -= half;
            moves++;
        }
        return moves;
    }
}
