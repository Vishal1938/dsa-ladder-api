import java.util.*;

class Solution {
    public int searchMountain(int[] mountain, int target) {
        for (int i = 0; i < mountain.length; i++)               // read the whole ridge from the start
            if (mountain[i] == target) return i;
        return -1;
    }
}
