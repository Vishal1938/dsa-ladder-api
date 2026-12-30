import java.util.*;

class Solution {
    public int[] findAllDesc(int[] desc, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            int lo = 0, hi = desc.length - 1, at = -1;
            while (lo <= hi) {
                int mid = lo + (hi - lo) / 2;
                if (desc[mid] == targets[q]) {
                    at = mid;
                    break;
                }
                // the list runs downwards, so a middle that is too big means the target is to its right
                if (desc[mid] > targets[q]) lo = mid + 1;
                else hi = mid - 1;
            }
            out[q] = at;
        }
        return out;
    }
}
