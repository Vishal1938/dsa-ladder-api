import java.util.*;

class Solution {
    public int maxFed(int[] appetite, int[] portions) {
        Arrays.sort(appetite);
        Arrays.sort(portions);
        int child = 0;
        for (int portion = 0; portion < portions.length && child < appetite.length; portion++)
            if (portions[portion] >= appetite[child]) child++;   // this portion settles the hungriest left
        return child;
    }
}
